# Map detected moods to Spotify playlist IDs (public editorial lists).
# You can replace these with your favorites.
MOOD_TO_PLAYLIST = {
    "happy":   "37i9dQZF1DXdPec7aLTmlC",  # Happy Hits!
    "sad":     "37i9dQZF1DX7qK8ma5wgG1",  # Life Sucks
    "angry":   "37i9dQZF1DX76Wlfdnj7AP",  # Beast Mode
    "neutral": "37i9dQZF1DX4WYpdgoIcn6",  # Chill Hits
    "surprise":"37i9dQZF1DWUa8ZRTfalHk",  # Pop Rising
    "fear":    "37i9dQZF1DWZeKCadgRdKQ",  # Deep Focus
    "disgust": "37i9dQZF1DWXRqgorJj26U",  # Rock Classics
}

DEFAULT_FALLBACK = MOOD_TO_PLAYLIST["neutral"]

def playlist_for_mood(mood: str) -> str:
    return MOOD_TO_PLAYLIST.get(mood.lower(), DEFAULT_FALLBACK)
