# 🔥 Fire Detection System

A real-time fire detection system built using **Python, OpenCV and YOLO (You Only Look Once)**. The application detects fire in video frames using a trained YOLO model and displays the detection results.

## ✨ Features

- **Live Camera Detection:** Detect fire through a webcam.
- **Video Input Detection:** Process prerecorded video files.
- **YOLO-Based Detection:** Uses a trained YOLO model for fire detection.
- **Frame Cropping:** Processes the left half of the video frame to reduce unnecessary computation.
- **Resolution Optimization:** Resizes frames to 640 × 360 for faster processing.
- **Real-Time Display:** Shows processed frames with detection results.

## 🛠️ Technologies Used

- Python
- OpenCV
- Ultralytics YOLO
- PyTorch
- NumPy

## 📁 Project Structure

```text
Fire Detection System/
│
├── assets/
│   └── fire_video.mp4
│
├── models/
│   └── Trained-model.pt
│
├── main.py
├── camera.py
├── fire_detector.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

**1. Clone the repository**

```bash
git clone <repository-url>
cd "Fire Detection System"
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the virtual environment (Git Bash)**

```bash
source .venv/Scripts/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Execute the following command:

```bash
python main.py
```

Select your preferred input source:

- Enter `0` for Live Camera.
- Enter `1` for Video File.

For video input, place your video inside the `assets` folder. Update the video filename in `main.py` if necessary.

Press **Q** to exit the detection window.

## 📦 Dependencies

All required Python packages and their versions are listed in `requirements.txt`.

Install them using:

```bash
pip install -r requirements.txt
```

## 🚀 Future Improvements

- Improve detection accuracy under different lighting conditions.
- Support multiple video input sources.
- Add fire detection alerts and notifications.
- Optimize model inference for better performance.
- Extend detection to additional fire-related scenarios.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes. It should not be considered a replacement for certified fire alarms or professional fire safety systems.