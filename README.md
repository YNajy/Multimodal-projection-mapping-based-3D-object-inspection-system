# Touchless 3D Inspection: Control Projection-Mapped Objects with Gestures and Voice

> **Bachelor's thesis:** *Multimodal Projection Mapping-Based 3D Object Inspection System Using Gesture and Voice Interaction*

Bachelor's thesis, Technical University of Sofia, Faculty of Computer Systems and Technologies (2026).
Author: Yana Najy · Supervisor: Prof. PhD Milena Lazarova

This project contains Python input modules that let a user inspect a projection-mapped 3D object hands-free, using **hand gestures** and **voice commands**. Recognized commands are sent as UDP messages to the rendering/projection application listening on `127.0.0.1:5052`.

## Modules

| File | Description |
|------|-------------|
| `gesture_control.py` | Webcam hand tracking (MediaPipe + OpenCV). Recognizes pinch → `ZOOM`, open hand → `ROTATE`, fist → `RESET`. |
| `voice_control.py` | Speech recognition (Google Speech API via `SpeechRecognition`). Maps spoken words to commands such as `ROTATE`, `ZOOM`, `RESET` and component selection (`HEAD`, `LEFT_ARM`, `RIGHT_ARM`, `LEFT_LEG`, `RIGHT_LEG`, `ARM`, `LEG`). |
| `send_test_command.py` | Small utility to send a single command manually, for testing the receiver. |

## Documents

- [Bachelor's thesis (PDF)](docs/Bachelor_Thesis_Multimodal_Projection_Mapping_3D_Inspection.pdf)
- [Thesis defense presentation (PDF)](docs/Thesis_Defense_Presentation.pdf)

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
python gesture_control.py   # press 'q' to quit
python voice_control.py
```
