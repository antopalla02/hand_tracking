import cv2

from modules.fingers_count import count_raised_fingers
from config.config import (
    FRAME_WIDTH, FRAME_HEIGHT,
    CIRCLE_RADIUS, CIRCLE_THICKNESS, LINE_THICKNESS,
    COLOR_RIGHT, COLOR_LEFT, COLOR_LINE, CONNECTIONS,
    FONT_SCALE, TEXT_THICKNESS,
)

def to_pixel(point, width, height):
    x_pixel = int(point.x * width)
    y_pixel = int(point.y * height)
    return (x_pixel, y_pixel)

def draw_hands(result, frame):
    labels = []
    for i, hand in enumerate(result.hand_landmarks):
        name_hand = result.handedness[i][0].display_name
        color = COLOR_RIGHT if name_hand == "Right" else COLOR_LEFT

        for point in hand:
            pos_pixel = to_pixel(point, FRAME_WIDTH, FRAME_HEIGHT)
            cv2.circle(img=frame, center=pos_pixel, radius=CIRCLE_RADIUS, color=color, thickness=CIRCLE_THICKNESS)

        for a, b in CONNECTIONS:
            pt1 = to_pixel(hand[a], FRAME_WIDTH, FRAME_HEIGHT)
            pt2 = to_pixel(hand[b], FRAME_WIDTH, FRAME_HEIGHT)
            cv2.line(frame, pt1, pt2, color=COLOR_LINE, thickness=LINE_THICKNESS)

        labels.append({
            "name": name_hand,
            "pos": to_pixel(hand[0], FRAME_WIDTH, FRAME_HEIGHT),
            "color": color,
            "raised_fingers": count_raised_fingers(result.hand_world_landmarks[i]),
        })
    return labels


def draw_label(frame, label):
    x = FRAME_WIDTH - label["pos"][0]
    y = label["pos"][1]
    cv2.putText(img=frame, text=label["name"], org=(x, y + 40), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=FONT_SCALE, color=label["color"], thickness=TEXT_THICKNESS)
    cv2.putText(img=frame, text=f"fingers: {label['raised_fingers']}", org=(x, y + 70), fontFace=cv2.FONT_HERSHEY_SIMPLEX, fontScale=FONT_SCALE, color=label["color"], thickness=TEXT_THICKNESS)
