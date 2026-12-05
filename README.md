# Hand Tracking

Real-time hand tracking and gesture-based drawing from the PC webcam, using **OpenCV** and **MediaPipe**.

## Features

- Hand tracking: 21 landmarks per hand, up to 2 hands, coloured by handedness (Left/Right)
- Gesture recognition with the MediaPipe Gesture Recognizer
- Raised-finger counter per hand, based on 3D landmark distances
- Air drawing with the index fingertip, with smoothing and a gesture vote buffer to reduce jitter
- Gesture to clear the canvas, key to change the drawing colour
- FPS counter

## Controls

| Input | Action |
|---|---|
| `q` | Show / hide the hand tracking overlay (landmarks, labels, FPS) |
| `d` | Enter / exit drawing mode |
| `a` | Change colour: hold up 1-5 fingers, then press `a` |
| `Pointing_Up` gesture (index finger up) | Draw (drawing mode only) |
| `Thumb_Down` gesture | Clear the canvas (drawing mode only) |
| `ESC` | Quit |

Colours: 1 finger red, 2 blue, 3 green, 4 purple, 5 azure. The default colour is orange.

## Tech stack

- [OpenCV](https://opencv.org/) — webcam capture and drawing
- [MediaPipe](https://developers.google.com/mediapipe) — hand landmarks and gesture recognition

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r config/requirements.txt
```

The model files in `models/` are included in the repository.

## Usage

```bash
python main.py
```

## Project structure

| Path | Content |
|---|---|
| `main.py` | Main loop: capture, detection, display, key handling |
| `modules/detector.py` | Creates the MediaPipe Gesture Recognizer |
| `modules/hand_tracking.py` | Draws landmarks, connections and labels |
| `modules/fingers_count.py` | Raised-finger counting from 3D landmarks |
| `modules/hand_drawing.py` | `HandDrawer`: canvas, smoothing, gesture buffer, colour |
| `config/config.py` | All settings (resolution, colours, thresholds) |
| `config/requirements.txt` | Python dependencies |
| `models/` | MediaPipe model files (`gesture_recognizer.task`, `hand_landmarker.task`) |

## Known limitations

- Finger counting is unreliable for the thumb when the hand is seen edge-on.
- Drawing uses the first detected hand only.
