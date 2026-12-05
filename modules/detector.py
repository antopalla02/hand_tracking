import mediapipe as mp  # type: ignore

from config.config import MODEL_PATH, NUM_HANDS


def create_detector():
    BaseOptions = mp.tasks.BaseOptions
    base_options = BaseOptions(model_asset_path = MODEL_PATH)
    GestureRecognizer = mp.tasks.vision.GestureRecognizer
    GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
    VisionRunningMode = mp.tasks.vision.RunningMode
    options = GestureRecognizerOptions(base_options = base_options ,  running_mode = VisionRunningMode.VIDEO , num_hands = NUM_HANDS)
    detector = GestureRecognizer.create_from_options(options)
    return detector
