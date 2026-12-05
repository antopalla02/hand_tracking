import cv2
import mediapipe as mp  # type: ignore
import time
from modules.detector import create_detector
from modules.hand_tracking import draw_hands, draw_label
from modules.hand_drawing import HandDrawer
from config.config import (
    FRAME_WIDTH, FRAME_HEIGHT,
    COLOR_TEXT, FONT_SCALE, TEXT_THICKNESS,
)


def draw_fps(frame, curr_time, prev_time) -> None:
    delta_time = curr_time - prev_time
    fps = int(1 / delta_time) if delta_time > 0 else 0
    cv2.putText(img=frame, text=f"FPS: {fps}", org=(20, 40), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=FONT_SCALE, color=COLOR_TEXT, thickness=TEXT_THICKNESS)


cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)


detector = create_detector()
time_sec = time.time()
show_tracking = False
drawer = HandDrawer()

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_RGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_RGB)
    prev_time_sec = time_sec
    time_sec = time.time()
    timestamp_ms = int(time_sec * 1000)
    result = detector.recognize_for_video(image=mp_image, timestamp_ms=timestamp_ms)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        show_tracking = not show_tracking
    if show_tracking:
        labels = draw_hands(result, frame)

    frame = cv2.flip(frame, 1)
    if show_tracking:
        draw_fps(frame, time_sec, prev_time_sec)
        for label in labels:
            draw_label(frame, label)

    if key == ord("d"):
        drawer.active = not drawer.active
        drawer.smoothed = None
    if drawer.active:    
        drawer.update(result, key)
        gray = cv2.cvtColor(drawer.canvas, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray, 1, 255, cv2.THRESH_BINARY)
        frame[mask > 0] = drawer.canvas[mask > 0]
    cv2.imshow("frame", frame)
    if key == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
detector.close()
