# Smart Attendance System Using Face Recognition

## Project Description

This project solves a common real-world problem: manual attendance is slow, repetitive, and error-prone.
The system uses computer vision to automate attendance using a webcam feed and face recognition.

It is built with:
- OpenCV for camera input, image processing, and UI overlays
- face_recognition (dlib-based) for face detection and matching
- CSV logging for lightweight attendance storage

## Why This Problem Matters

In classrooms, labs, and clubs, attendance is often recorded manually.
This causes:
- time loss in every session
- mistakes in name entry
- opportunity for proxy attendance

This project demonstrates how course concepts from Python and computer vision can solve a practical daily workflow problem in a simple and usable way.

## Core Features

- Load known faces from the images folder
- Use image filename as person name (example: skand.jpg -> Skand)
- Encode known faces once at startup
- Detect and recognize faces from webcam in real time
- Draw bounding boxes and labels on video feed
- Mark only known faces in attendance.csv with timestamp
- Avoid duplicate marking for the same person in a single app session
- Label unrecognized faces as Unknown
- Handle no-face scenes gracefully

## Project Structure

```text
Smart-Attendence-System/
├── main.py
├── images/
│   ├── skand.jpg
│   ├── pranjal.jpg
│   └── sourish.jpg
├── attendance.csv
├── requirements.txt
├── README.md
└── PROJECT_REPORT.md
```

## Installation

### 1. Clone repository

```bash
git clone https://github.com/SkandSingh/Smart-Attendence-System.git
cd Smart-Attendence-System
```

### 2. Create and activate virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Add Known Faces

1. Place clear front-face images in images.
2. Ensure one face per image.
3. Filename becomes label name.

Examples:
- skand.jpg -> Skand
- john_doe.png -> John_Doe

## How to Run

```bash
python main.py
```

Press q to quit.

## Output Behavior

- Known person: green box + name label, attendance marked once per session
- Unknown person: red box + Unknown label
- No face in frame: No face detected message

Sample attendance.csv output:

```csv
Name,Time
Skand,23:01:00
Pranjal,23:01:04
Sourish,23:01:13
```

## Current Accuracy/Performance Settings

Configured in main.py:
- FRAME_SCALE = 0.5
- MATCH_TOLERANCE = 0.48
- DETECTION_MODEL = "hog"
- UPSAMPLE_TIMES = 1

These settings balance recognition quality and real-time speed for laptop webcams.

## Troubleshooting

- Camera not opening on macOS:
  Allow camera permissions for Terminal or VS Code in System Settings.
- Faces not detected:
  Improve lighting, reduce camera distance, use clearer training images.
- Wrong matches:
  Use better reference images and slightly reduce MATCH_TOLERANCE.
- face_recognition_models import issue:
  Keep setuptools version below 81 (already pinned in requirements.txt).

## Learning Outcomes

This project demonstrates:
- practical use of face encoding and matching pipeline
- real-time frame optimization trade-offs
- structured Python code with reusable functions
- clean project documentation and reproducible setup

## Submission Checklist

- GitHub Repository: public and version controlled
- Project Report: see PROJECT_REPORT.md
- README: setup and usage instructions included
