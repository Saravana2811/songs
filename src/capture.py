import cv2
from utils.logger import get_logger

logger = get_logger(__name__)

def open_camera(index: int = 0):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError("Cannot open webcam. Try index=1 or close other apps using camera.")
    logger.info("Webcam opened.")
    return cap

def read_frame(cap):
    ok, frame = cap.read()
    if not ok:
        raise RuntimeError("Failed to read frame from webcam.")
    return frame

def overlay_text(frame, text: str, org=(18, 40)):
    cv2.putText(frame, text, org, cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2, cv2.LINE_AA)
    return frame
