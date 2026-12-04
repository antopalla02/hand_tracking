"""config file"""

# Webcam
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ML model from MediaPipe
MODEL_PATH = "hand_landmarker.task"
NUM_HANDS = 2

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
