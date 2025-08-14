import cv2
from deepface import DeepFace
from utils.logger import get_logger

logger = get_logger(__name__)

class EmotionDetector:
    """
    Wrapper around DeepFace for per-frame emotion detection.
    """

    def __init__(self, detector_backend: str = "opencv"):
        # backends: opencv, mtcnn, retinaface, mediapipe, yolov8, etc.
        self.backend = detector_backend
        logger.info(f"EmotionDetector initialized with backend={self.backend}")

    @staticmethod
    def _bgr_to_rgb(frame):
        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    def predict(self, frame) -> tuple[str, float]:
        """
        Returns (dominant_emotion, confidence_estimate)
        If detection fails, returns ('neutral', 0.0)
        """
        try:
            rgb = self._bgr_to_rgb(frame)
            res = DeepFace.analyze(
                img_path = rgb,
                actions = ["emotion"],
                detector_backend = self.backend,
                enforce_detection = False,
                prog_bar = False
            )
            # DeepFace may return dict or list[dict]
            if isinstance(res, list):
                res = res[0]
            dominant = res.get("dominant_emotion", "neutral")
            scores = res.get("emotion", {})
            conf = float(scores.get(dominant, 0.0)) if isinstance(scores, dict) else 0.0
            return dominant.lower(), conf
        except Exception as e:
            logger.warning(f"Emotion prediction failed: {e}")
            return "neutral", 0.0
