# 🖱️ AI Smart Virtual Mouse

An AI-powered virtual mouse that allows users to control the computer cursor using **hand gestures** captured through a webcam. The project uses **Computer Vision, MediaPipe Hand Tracking, OpenCV, and PyAutoGUI** to provide touch-free mouse interaction.

## 🚀 Features

- 🖐️ Real-time hand detection and tracking
- 🖱️ AI-based cursor movement
- ✋ Finger-based gesture recognition
- 👆 Air Click using index-finger movement
- 🤏 Pinch-to-Drag functionality
- 📜 Gesture-based scrolling
- 🖱️ Right-click gesture support
- 🎯 EMA-based cursor smoothing
- 🔒 Safe mouse-button release
- 📷 Real-time webcam interface

## 🛠️ Technologies Used

- **Python**
- **OpenCV**
- **MediaPipe**
- **PyAutoGUI**
- **NumPy**
- **Computer Vision**
- **Hand Landmark Detection**
- **Gesture Recognition**

## 📁 Project Architecture

```text
AI-Smart-Virtual-Mouse/
│
├── main.py
├── README.md
├── requirements.txt
│
└── src/
    │
    ├── hand_tracking/
    │   ├── __init__.py
    │   ├── detector.py
    │   ├── landmarks.py
    │   └── utils.py
    │
    ├── controllers/
    │   └── mouse_controller.py
    │
    ├── gestures/
    │   └── air_click.py
    │
    └── camera/
        └── camera.py

⚙️ How It Works

Webcam
   ↓
OpenCV
   ↓
MediaPipe Hand Detection
   ↓
Hand Landmarks
   ↓
Gesture Recognition
   ↓
Mouse Controller
   ↓
Computer Interaction

The webcam captures the user's hand movements. MediaPipe detects hand landmarks, which are processed to identify gestures. The detected gestures are then converted into mouse actions using PyAutoGUI.

✋ Supported Gestures
Gesture	Action
☝️ Index Finger	Cursor Movement / Air Click
🤏 Pinch	Toggle Drag
✋ Hand Gesture	Scrolling / Other Controls
👉 Configured Gesture	Right Click
🖱️ Pinch + Movement	Drag Objects

🎯 Cursor Control

The index finger position is mapped from the webcam frame to the computer screen.

EMA (Exponential Moving Average) smoothing is used to reduce cursor shaking and provide smoother movement.

🤏 Pinch-to-Drag

The distance between the thumb tip and index-finger tip is calculated.

When the distance remains below the configured threshold for a few frames:

Pinch → Drag ON
Move Hand → Drag Object
Pinch Again → Drag OFF

🖱️ Mouse Controller

mouse_controller.py manages:

Cursor movement
Left click
Right click
Double click
Drag start
Drag movement
Drag release
Scrolling
Safety mouse release

⚡ Performance Optimization

Potential optimizations include:

Detect only one hand
Reduce unnecessary computations
Avoid repeated PyAutoGUI actions
Use gesture cooldowns
Use gesture state machines
Reduce excessive debug rendering
Optimize webcam resolution
Keep gesture modules independent
Process only required landmarks

🖥️ Desktop Application Plan

The final project can be converted into a desktop application using PySide6.

Possible interface:
┌─────────────────────────────────────────┐
│          AI SMART VIRTUAL MOUSE         │
├─────────────────────────────────────────┤
│                                         │
│           Camera Preview                │
│                                         │
├─────────────────────────────────────────┤
│ Status: MOVE MODE                       │
│                                         │
│ [ Start Virtual Mouse ]                 │
│ [ Stop Virtual Mouse  ]                 │
│                                         │
│ Air Click       [ ON / OFF ]            │
│ Drag            [ ON / OFF ]            │
│ Scroll          [ ON / OFF ]            │
│ Right Click     [ ON / OFF ]            │
│                                         │
│ Cursor Sensitivity:  ─────●────         │
│ Scroll Speed:        ───●──────         │
│                                         │
│ [ Settings ]               [ Exit ]     │
└─────────────────────────────────────────┘

📦 Desktop Packaging

Once the PySide6 GUI is complete, the project can be packaged as a Windows executable.

Possible tool:

PyInstaller

Example:

pyinstaller --onefile --windowed main.py

🚀 Future Enhancements

Future improvements can include:

Reliable Right Click
Dedicated Double Click
Smooth proportional scrolling
Horizontal scrolling
Middle Click
Gesture customization
Gesture calibration
Multi-hand support
User profiles
User-specific thresholds
Machine Learning gesture classifier

⚠️ Limitations

Performance may be affected by:

Poor lighting
Camera quality
Low frame rate
Background complexity
Hand occlusion
Very fast movements
Incorrect hand distance
Similar gestures
MediaPipe tracking errors
PyAutoGUI operating-system behavior

🎓 Learning Outcomes

This project provides practical knowledge in:

Artificial Intelligence
Gesture recognition
Intelligent interaction systems
Computer Vision
Webcam processing
Hand detection
Landmark tracking
Python
Object-oriented programming
Modular architecture
Real-time processing
Human-Computer Interaction
Natural User Interfaces
Gesture interaction
Touchless control
Software Engineering
Modular design
Debugging
State management
Testing
Git
GitHub
GUI Development
PySide6
Desktop application architecture

📊 Development Roadmap

[✓] Project Setup
      ↓
[✓] Webcam Integration
      ↓
[✓] MediaPipe Hand Detection
      ↓
[✓] 21 Landmark Tracking
      ↓
[✓] Finger State Detection
      ↓
[✓] Cursor Movement
      ↓
[✓] Camera-to-Screen Mapping
      ↓
[✓] EMA Cursor Smoothing
      ↓
[✓] Air Click
      ↓
[✓] Pinch Drag
      ↓
[✓] Gesture Scrolling
      ↓
[~] Right Click
      ↓
[ ] Double Click
      ↓
[ ] Gesture Conflict Prevention
      ↓
[ ] Gesture Manager
      ↓
[ ] Refactor Gestures into Modules
      ↓
[ ] PySide6 Desktop Application
      ↓
[ ] Settings Interface
      ↓
[ ] Testing and Optimization
      ↓
[ ] Windows EXE Packaging
      ↓
[ ] Final Documentation


📄 License

This project is developed primarily for:

Educational purposes
Academic projects
Computer Vision research
Human-Computer Interaction experimentation

👨‍💻 Author
Madhav M. Binu

B.Tech Computer Science and Engineering

Specialization: Artificial Intelligence & Machine Learning
