import cv2
import numpy as np
from collections import deque, Counter
from modules.fingers_count import count_raised_fingers

from modules.hand_tracking import to_pixel
from config.config import (
    FRAME_WIDTH, FRAME_HEIGHT,
    DRAW_GESTURE, DRAW_COLOR, DRAW_THICKNESS,
    SMOOTHING_ALPHA, MIN_GESTURE_SCORE, MIN_VOTES, BUFFER_SIZE,
    FINGERTIP_INDEX,
)


class HandDrawer:
    def __init__(self):
        self.canvas = np.zeros((FRAME_HEIGHT, FRAME_WIDTH, 3), dtype=np.uint8)
        self.smoothed = None
        self.buffer = deque(maxlen=BUFFER_SIZE)
        self.color = DRAW_COLOR["default"]
        self.active = False

    def stable_gesture(self, result):
        raw = "None"
        if result.gestures:
            best = result.gestures[0][0]
            if best.score >= MIN_GESTURE_SCORE:
                raw = best.category_name
        self.buffer.append(raw)
        gesture, votes = Counter(self.buffer).most_common(1)[0]
        return gesture if votes >= MIN_VOTES else "None"

    def update(self, result, key):
        gesture = self.stable_gesture(result)
        cv2.circle(self.canvas , (620,30), 10, self.color, -1 )

        if key == ord("a"):
            self.update_color(result)

        if gesture == DRAW_GESTURE and result.hand_landmarks:
            tip = to_pixel(result.hand_landmarks[0][FINGERTIP_INDEX], FRAME_WIDTH, FRAME_HEIGHT)
            point = (FRAME_WIDTH - tip[0], tip[1])
            if self.smoothed is None:
                new_point = point
            else:
                new_point = (int(SMOOTHING_ALPHA * point[0] + (1 - SMOOTHING_ALPHA) * self.smoothed[0]),
                             int(SMOOTHING_ALPHA * point[1] + (1 - SMOOTHING_ALPHA) * self.smoothed[1]))
                cv2.line(self.canvas, self.smoothed, new_point, self.color, DRAW_THICKNESS)
            self.smoothed = new_point
        elif gesture == "Thumb_Down":
            self.clear()
        elif gesture != DRAW_GESTURE:
            self.smoothed = None

    def clear(self):
        self.canvas[:] = 0
        self.smoothed = None

    def update_color(self , result):
        if not result.hand_world_landmarks:
            return
        fingers = count_raised_fingers(result.hand_world_landmarks[0])
        self.color = DRAW_COLOR.get(str(fingers), self.color)