<<<<<<< HEAD
# Driver Drowsiness Detection

A real-time driver drowsiness detection prototype built with Python, OpenCV, and a TensorFlow/Keras convolutional neural network. It uses a webcam to detect a face and eyes, classifies eye images as **closed** or **open**, and displays an alert. If closed eyes are detected continuously for about two seconds, the program sounds a beep.

> **Safety notice:** This is an educational prototype, not a certified driver-monitoring or safety system. Do not rely on it to prevent accidents or use it as a substitute for rest and safe driving practices.

## Features

- Webcam-based face and eye detection using OpenCV Haar cascades
- CNN-based eye-state classification
- On-screen **ALERT** and **DROWSY** status
- Audible warning after sustained eye closure
- Separate training and real-time detection scripts

## Project files

- `main.py` — starts webcam detection and loads the trained model
- `train.py` — loads the image dataset, trains the CNN, and saves the model
- `drowsiness_model.h5` — trained Keras model used by the detector
- `dataset/` — training images

## Requirements

- Windows (the alarm uses the Windows-only `winsound` module)
- Python 3.9 or newer
- A working webcam

Python packages:

- TensorFlow
- OpenCV (`opencv-python`)
- NumPy

## Setup

Open a terminal in the project directory, then create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install tensorflow opencv-python numpy
```

TensorFlow compatibility depends on your Python version and hardware. If installation fails, use a Python version supported by the TensorFlow release available for your platform.

## Dataset layout

`train.py` expects the images in these exact directories:

```text
dataset/
└── train/
    ├── closed/
    │   └── Closed/
    │       ├── image1.jpg
    │       └── ...
    └── open/
        └── Open/
            ├── image1.jpg
            └── ...
```

The images are resized to 64 × 64 pixels. The script assigns label `0` to **Closed** and label `1` to **Open**. Keep the directory names and nesting consistent with the layout above.

## Train the model

From the project root, run:

```powershell
python train.py
```

After training completes, the script saves `drowsiness_model.h5` in the project root. Training uses five epochs as currently configured in the script.

## Run real-time detection

Ensure `drowsiness_model.h5` exists in the project root, then run:

```powershell
python main.py
```

Allow camera access if prompted. Press **Q** in the video window to quit. The current implementation treats no detected eyes as closed eyes and triggers the warning after approximately two seconds of continuous detection; the beep is rate-limited to once every five seconds.

## Push this project to GitHub

1. Create a **new empty repository** on GitHub. Do not initialize it with a README if you already have this local README.
2. In a terminal opened at the project root, initialize Git and commit the files:

```powershell
git init
git add README.md main.py train.py
git add drowsiness_model.h5 dataset alarm.wav
git status
git commit -m "Add driver drowsiness detection project"
git branch -M main
```

3. Copy the repository's HTTPS or SSH URL from GitHub, then connect and push:

```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the URL with your repository's actual URL. Review `git status` before committing. GitHub blocks regular Git files larger than 100 MB; use Git LFS for large model/data files or leave those files out and document how to obtain them. Make sure you have permission to share the dataset and any included audio or model assets.

## Notes

- The camera is selected as device `0` in the current script. If your webcam is not detected, check that it is available to other applications.
- The alarm uses `winsound.Beep`, so the real-time script is Windows-specific.
- Model accuracy depends on the quality and variety of the training images and should be evaluated before any demonstration.
=======
# Driver-Drowsiness-Detection-IoT
Driver Drowsiness Detection System using Python, OpenCV, MediaPipe and ESP32.
>>>>>>> d7e8cb15391124a17446e15ddfea750c8009b8d4
