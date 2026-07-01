# 🚗 Driver Drowsiness Detection System

A real-time Driver Drowsiness Detection System built using **Python, OpenCV, MediaPipe, and Flask** to monitor driver alertness and prevent accidents.

---

## 📌 Overview

This project detects signs of drowsiness such as **eye closure and fatigue** using computer vision techniques. When drowsiness is detected, an **alert sound** is triggered to warn the driver.

The system also includes a **web-based interface** to stream live video and display results in real-time.

---

## 🚀 Features

* 👁️ Real-time eye tracking using MediaPipe
* ⚠️ Detects drowsiness based on eye aspect ratio
* 🔊 Alarm system to alert the driver
* 🌐 Flask-based web interface for live monitoring
* 🎥 Live video streaming

---

## 🛠️ Technologies Used

* Python
* OpenCV
* MediaPipe
* Flask
* NumPy

---

## 📂 Project Structure

```
driver-drowsiness-detection/
│
├── app.py
├── detector.py
├── alarm.wav
│
└── templates/
    └── index.html
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/devahi2006/driver-drowsiness-detection
cd driver-drowsiness-detection
```

### 2️⃣ Install dependencies

```
pip install opencv-python mediapipe flask numpy pygame
```

### 3️⃣ Run the application

```
python app.py
```

---

## ▶️ Usage

1. Run the Flask app
2. Open browser and go to:
   http://127.0.0.1:5000
3. Allow camera access
4. System will start detecting drowsiness in real-time

---

## 📸 Output

* Live webcam feed displayed on webpage
* Alerts triggered when drowsiness is detected

---

## 🔮 Future Improvements

* Improve accuracy using deep learning models
* Add mobile app integration
* Deploy on cloud for remote monitoring
* Add face recognition for personalized alerts

---

## 🙌 Acknowledgements

* OpenCV
* MediaPipe
* Flask community

---

## 📬 Contact

If you have suggestions or feedback, feel free to connect with me on LinkedIn!

---

⭐ If you like this project, give it a star on GitHub!
