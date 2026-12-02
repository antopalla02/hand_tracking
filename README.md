# Hand Tracking

Real-time tracking from the PC webcam using **OpenCV** and **MediaPipe**.

## Roadmap

- **v1 (current):** hand tracking — detect a hand from the webcam stream and draw its 21 landmarks.
- **Next:** extend to other body parts (face, pose, ...).

## Tech stack

- [OpenCV](https://opencv.org/) — webcam capture and drawing
- [MediaPipe](https://developers.google.com/mediapipe) — hand landmark detection

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Press `q` to quit.
