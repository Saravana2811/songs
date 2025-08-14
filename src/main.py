import cv2
from collections import deque, Counter
from src.capture import open_camera, read_frame, overlay_text
from src.detect_emotion import EmotionDetector
from src.mood_mapping import playlist_for_mood
from src.spotify_api import make_spotify, fetch_tracks_from_playlist, open_playlist
from utils.logger import get_logger

logger = get_logger(__name__)

SMOOTH_WINDOW = 12      # number of recent predictions to smooth over
PREDICT_EVERY_N = 10    # analyze every N frames for speed

def smooth_majority(buffer: deque[str]) -> str:
    if not buffer:
        return "neutral"
    c = Counter(buffer)
    return c.most_common(1)[0][0]

def main():
    cap = open_camera(0)
    detector = EmotionDetector(detector_backend="opencv")
    sp = make_spotify()

    hist = deque(maxlen=SMOOTH_WINDOW)
    stable_mood = "neutral"
    last_announced = None
    frame_idx = 0

    print("\nControls: [R] refresh playlist  |  [O] open playlist in browser  |  [Q] quit\n")

    try:
        while True:
            frame = read_frame(cap)
            frame_idx += 1

            if frame_idx % PREDICT_EVERY_N == 0:
                mood, conf = detector.predict(frame)
                hist.append(mood)
                new_stable = smooth_majority(hist)
                if new_stable != stable_mood:
                    stable_mood = new_stable
                    logger.info(f"Stable mood: {stable_mood}")

            display = overlay_text(frame.copy(), f"Mood: {stable_mood.upper()}")
            cv2.imshow("Mood → Spotify (Q to quit, R refresh, O open)", display)

            key = cv2.waitKey(1) & 0xFF
            if key in (ord('q'), ord('Q')):
                break

            # Fetch & print recommendations when mood changes or 'R' pressed
            if stable_mood != last_announced or key in (ord('r'), ord('R')):
                last_announced = stable_mood
                playlist_id = playlist_for_mood(stable_mood)
                tracks = fetch_tracks_from_playlist(sp, playlist_id)
                print("\n" + "="*60)
                print(f"Mood: {stable_mood} → {len(tracks)} tracks from playlist")
                for i, t in enumerate(tracks[:12], 1):
                    print(f"{i:02d}. {t['name']} — {t['artists']}  [{t['url']}]")
                print("="*60)

            # Open playlist in browser
            if key in (ord('o'), ord('O')):
                playlist_id = playlist_for_mood(stable_mood)
                open_playlist(sp, playlist_id)

    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
