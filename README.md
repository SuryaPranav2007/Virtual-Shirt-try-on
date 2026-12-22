# 👕 Virtual Try-On: AI-Powered Clothing Visualization

A real-time virtual clothing visualization system built using **Python, OpenCV, and MediaPipe-based pose detection**. The project overlays transparent shirt images onto a user's body through a live webcam feed, enabling users to visualize different clothing options without physically changing garments.

The project explores how Computer Vision and AI-powered visualization can enhance the modern retail and e-commerce experience.

---

## Project Overview

Traditional clothing trials can be time-consuming, especially in retail environments with crowded fitting rooms and long queues.

The Virtual Try-On project aims to address this challenge by providing a digital clothing visualization experience. Using real-time pose detection, the system identifies the user's shoulder positions and dynamically adjusts the size and placement of a shirt overlay.

The current implementation is a working 2D prototype, with 3D garment visualization and multi-angle support proposed as future enhancements.

## Features

- **Real-Time Pose Detection:** Detects human body landmarks using a MediaPipe-based pose detection system.
- **Live Webcam Integration:** Processes the webcam feed continuously.
- **Dynamic Shirt Overlay:** Adjusts shirt size and position according to detected shoulder coordinates.
- **Multiple Clothing Options:** Switch between different shirt designs using keyboard controls.
- **Background Preservation:** Maintains the original webcam background while overlaying the garment.
- **Interactive Interface:** Simple keyboard-based controls for seamless shirt selection.
- **PNG Transparency Support:** Uses transparent clothing images for more natural overlays.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image processing and webcam handling |
| cvzone | Pose detection utilities and transparent PNG overlay |
| MediaPipe | Human pose landmark detection |
| NumPy | Image array processing through OpenCV |

## How It Works

The system follows a real-time computer vision pipeline:

1. **Webcam Input:** Captures live frames from the webcam.
2. **Frame Processing:** Mirrors the webcam image for a natural user experience.
3. **Pose Detection:** Identifies body landmarks, including the left and right shoulders.
4. **Garment Scaling:** Calculates the shirt width based on the distance between the shoulders.
5. **Position Alignment:** Determines the shirt's placement using shoulder coordinates and a collar offset.
6. **Image Overlay:** Resizes and overlays the transparent shirt PNG onto the webcam frame.
7. **Real-Time Display:** Displays the processed output continuously.

## Installation & Setup

### Prerequisites

- Python 3.10 or a compatible Python version
- A working webcam
- Visual Studio Code or another Python IDE
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/SuryaPranav2007/Virtual-Shirt-try-on.git
```

### 2. Navigate to the Project Directory

```bash
cd Virtual-Shirt-try-on
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
pip install opencv-python cvzone mediapipe
```

### 6. Run the Application

```bash
python main.py
```

Ensure your webcam is connected and the required clothing images are present in the `Resources/Shirts/` directory.

## Controls

| Key | Action |
|---|---|
| `A` | Switch to the previous shirt |
| `D` | Switch to the next shirt |
| `Q` | Quit the application |

## Project Structure

```text
Virtual-Shirt-try-on/
│
├── Resources/
│   └── Shirts/
│       ├── 1.png
│       ├── 2.png
│       ├── Bright Orange Crew-Neck T-Shirt.png
│       ├── Plain Black Crew-Neck T-Shirt Mockup.png
│       └── Plain White Crew-Neck T-Shirt Mockup.png
│
├── main.py
├── pose_landmarker.task
├── README.md
└── .gitignore
```

## Current Implementation

The current prototype supports:

- Real-time 2D pose landmark detection.
- Shoulder-based garment scaling.
- Dynamic shirt placement.
- Transparent PNG garment overlays.
- Webcam-based clothing visualization.
- Multiple shirt selection.

The prototype performs best when the user is facing the camera in a frontal or near-frontal position.

##  Limitations

The current system uses a 2D overlay approach, which introduces certain limitations:

- Garment alignment may become inaccurate when the user rotates significantly.
- The shirt overlay does not dynamically deform according to body movement.
- Realistic fabric simulation and body-specific fitting are not implemented.
- The system does not yet provide a full web or mobile shopping interface.

These limitations define the scope for further development.

## Future Scope

The project can be extended into a more advanced AI-powered virtual fitting solution.

### 1. 3D Garment Integration
Integrate 3D clothing models for realistic garment rendering and improved body alignment.

### 2. Multi-Angle Try-On
Enable users to rotate freely and visualize garments from different viewing angles.

### 3. E-Commerce Integration
Integrate the virtual try-on system into online shopping platforms and retail applications.

### 4. Mobile & Web Deployment
Develop scalable interfaces for mobile devices and web-based applications.


## Developer

**Surya Pranav P**


## 📜 Disclaimer

This project is a prototype developed for educational and experimental purposes. The current implementation provides 2D clothing visualization and does not guarantee accurate physical garment sizing,
