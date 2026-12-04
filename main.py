import cv2
import mediapipe as mp  # type: ignore
import time

from config import (
    FRAME_WIDTH, FRAME_HEIGHT, MODEL_PATH, NUM_HANDS,
    CIRCLE_RADIUS, CIRCLE_THICKNESS, LINE_THICKNESS,
    COLOR_RIGHT, COLOR_LEFT, COLOR_LINE, COLOR_TEXT, CONNECTIONS,
    FONT_SCALE, TEXT_THICKNESS,
)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

BaseOptions = mp.tasks.BaseOptions
base_options = BaseOptions(model_asset_path = MODEL_PATH)
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode
options = HandLandmarkerOptions(base_options = base_options ,  running_mode = VisionRunningMode.VIDEO , num_hands = NUM_HANDS)
detector = HandLandmarker.create_from_options(options)

time_sec = time.time()

def to_pixel(point , width , height):
    x_pixel = int(point.x*width)
    y_pixel = int(point.y*height)
    return(x_pixel,y_pixel)

fps = 0

while True :
    ret , frame = cap.read()
    
    if not ret:
        break
    labels = []
    shape = frame.shape
    frame_RGB = cv2.cvtColor(frame , cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB , data= frame_RGB) 
    prev_time_sec = time_sec
    time_sec = time.time()
    timestamp_ms = int(time_sec*1000)
    result = detector.detect_for_video(image = mp_image , timestamp_ms = timestamp_ms)
    for i, hand in enumerate(result.hand_landmarks):
        name_hand = result.handedness[i][0].display_name
        if name_hand == "Right":
            color = COLOR_RIGHT
        else:
            color = COLOR_LEFT
        for point in hand:
            pos_pixel = to_pixel(point , width= FRAME_WIDTH , height= FRAME_HEIGHT)
            cv2.circle(img= frame, center=pos_pixel, radius=CIRCLE_RADIUS, color= color, thickness=CIRCLE_THICKNESS)
        for a,b in CONNECTIONS:
            pt1 = to_pixel(hand[a], width= FRAME_WIDTH , height= FRAME_HEIGHT)
            pt2 = to_pixel(hand[b], width= FRAME_WIDTH , height= FRAME_HEIGHT)
            cv2.line(frame, pt1, pt2, color= COLOR_LINE, thickness=LINE_THICKNESS)
        labels.append({"name": name_hand , "pos": to_pixel(hand[0] , FRAME_WIDTH , FRAME_HEIGHT) , "color": color})
    delta_time = (time_sec-prev_time_sec)
    if delta_time > 0: 
        fps = int(1/delta_time)

    frame = cv2.flip(frame, 1)
    frame = cv2.putText(img= frame, text= f"FPS: {fps}", org= (FRAME_WIDTH-620, FRAME_HEIGHT-440), fontFace= cv2.FONT_HERSHEY_SIMPLEX, fontScale= FONT_SCALE, color= COLOR_TEXT, thickness= TEXT_THICKNESS)
    for label in labels:
        frame = cv2.putText(img= frame, text= label["name"], org= (FRAME_WIDTH - label["pos"][0] , label["pos"][1] + 40), fontFace= cv2.FONT_HERSHEY_SIMPLEX, fontScale= FONT_SCALE, color= label["color"], thickness= TEXT_THICKNESS)
    cv2.imshow("frame" , frame)
    if cv2.waitKey(1) & 0xFF == 27:  #check if ESC pressed
        break        
    
cap.release()
cv2.destroyAllWindows()
detector.close()