# Touchless 3D Inspection: Control Projection-Mapped Objects with Gestures and Voice

> **Bachelor's thesis:** *Multimodal Projection Mapping-Based 3D Object Inspection System Using Gesture and Voice Interaction*

Bachelor's thesis, Technical University of Sofia, Faculty of Computer Systems and Technologies (2026).
Author: Yana Najy · Supervisor: Prof. PhD Milena Lazarova

This project contains Python input modules that let a user inspect a projection-mapped 3D object hands-free, using **hand gestures** and **voice commands**. Recognized commands are sent as UDP messages to the rendering/projection application listening on `127.0.0.1:5052` (configurable in `src/config.py`).

## Project structure

```
├── src/
│   ├── gesture_control.py     # Webcam hand tracking (MediaPipe + OpenCV): pinch → ZOOM, open hand → ROTATE, fist → RESET
│   ├── voice_control.py       # Speech recognition: rotate/zoom/reset and part selection (HEAD, LEFT_ARM, RIGHT_ARM, LEFT_LEG, RIGHT_LEG, ARM, LEG)
│   ├── send_test_command.py   # Send a single command manually to test the receiver
│   ├── udp_client.py          # Shared UDP sender used by all modules
│   └── config.py              # Receiver address (host/port)
├── docs/
│   ├── thesis/                # Full bachelor's thesis (PDF)
│   └── presentation/          # Thesis defense slides (PDF)
├── requirements.txt
└── README.md
```

## Documents

- [Bachelor's thesis (PDF)](docs/thesis/Bachelor_Thesis_Multimodal_Projection_Mapping_3D_Inspection.pdf)
- [Thesis defense presentation (PDF)](docs/presentation/Thesis_Defense_Presentation.pdf)

## Setup

```bash
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On macOS, PyAudio needs PortAudio: `brew install portaudio`.

## Usage

Start the receiving application (listening for UDP on port 5052), then run one or both input modules:

```bash
python src/gesture_control.py   # press 'q' to quit
python src/voice_control.py
```
