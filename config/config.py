"""config file"""
from pathlib import Path

# Webcam
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ML model from MediaPipe
MODEL_PATH = str(Path(__file__).resolve().parent.parent / "models" / "gesture_recognizer.task")
NUM_HANDS = 1

# Circles and lines
CIRCLE_RADIUS = 5        
CIRCLE_THICKNESS = -1    
LINE_THICKNESS = 2       

COLOR_RIGHT = (255, 0, 0)  
COLOR_LEFT = (0, 0, 255)   
COLOR_LINE = (255, 255, 255)  

# Text (FPS and tags)
FONT_SCALE = 0.8
TEXT_THICKNESS = 1
COLOR_TEXT = (255, 255, 255)  

# landmarks of hand 
CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),        
    (0, 5), (5, 6), (6, 7), (7, 8),        
    (5, 9), (9, 10), (10, 11), (11, 12),   
    (9, 13), (13, 14), (14, 15), (15, 16), 
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),                               
]

#Finger count
FINGERS = [(0,8), (0,12), (0,16), (0,20)]
THUMB_REACH_THRESHOLD = 1.1  # d(4,17) / d(3,17): sopra = pollice esteso
FINGERS_RATIO_THRESHOLD = 1.3  

# Drawing
DRAW_GESTURE = "Pointing_Up"
DRAW_THICKNESS = 6
FINGERTIP_INDEX = 8          
SMOOTHING_ALPHA = 0.2        
MIN_GESTURE_SCORE = 0.5
MIN_VOTES = 5                
BUFFER_SIZE = 10

#SET COLOR
DRAW_COLOR = {                # colori in BGR
    "default": (0, 165, 255),     # arancione (all'avvio)
    "1": (0, 0, 255),             # rosso
    "2": (255, 0, 0),             # blu
    "3": (0, 255, 0),             # verde
    "4": (200, 0, 128),           # viola
    "5": (255, 191, 0),           # azzurro
}
