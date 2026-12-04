import cv2
import mediapipe as mp  # type: ignore
import time
from hand_tracking import draw_hands, draw_label
from config import (
    FRAME_WIDTH, FRAME_HEIGHT, MODEL_PATH, NUM_HANDS,
    COLOR_TEXT, FONT_SCALE, TEXT_THICKNESS,
)


def draw_fps(frame, curr_time, prev_time) -> None:
    delta_time = curr_time - prev_time
    fps = int(1 / delta_time) if delta_time > 0 else 0
    cv2.putText(img=frame, text=f"FPS: {fps}", org=(20, 40), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=FONT_SCALE, color=COLOR_TEXT, thickness=TEXT_THICKNESS)


def create_detector():
    BaseOptions = mp.tasks.BaseOptions
    base_options = BaseOptions(model_asset_path = MODEL_PATH)
    HandLandmarker = mp.tasks.vision.HandLandmarker
    HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
    VisionRunningMode = mp.tasks.vision.RunningMode
    options = HandLandmarkerOptions(base_options = base_options ,  running_mode = VisionRunningMode.VIDEO , num_hands = NUM_HANDS)
    detector = HandLandmarker.create_from_options(options)
    return detector


cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)


detector = detector_init()
time_sec = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_RGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_RGB)
    prev_time_sec = time_sec
    time_sec = time.time()
    timestamp_ms = int(time_sec * 1000)
    result = detector.detect_for_video(image=mp_image, timestamp_ms=timestamp_ms)
    labels = draw_hands(result, frame)
    frame = cv2.flip(frame, 1)
    fps_count(frame, time_sec, prev_time_sec)
    for label in labels:
        draw_label(frame, label)

    cv2.imshow("frame", frame)
    if cv2.waitKey(1) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
detector.close()
