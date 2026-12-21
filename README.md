# AI-Based Offline Object Detection System for Visually Impaired People

## 📌 Project Overview

The AI-Based Offline Object Detection System is designed to help visually impaired people identify objects in their surroundings using artificial intelligence and voice assistance.

The system uses a camera to capture the surrounding environment and applies a pre-trained YOLOv8 deep learning model to detect objects in real time. When an object is detected, the system announces its name through voice output using Text-to-Speech (TTS).

Unlike many existing solutions that depend on internet connectivity or cloud processing, this system performs object detection locally using a pre-trained model stored on the device.

The main goal is to improve safety, independence, and environmental awareness for visually impaired individuals.

## 🎯 Objectives

- Develop an offline real-time object detection system.
- Detect common objects using an AI-based model.
- Help visually impaired people identify nearby objects.
- Provide voice alerts for detected objects.
- Reduce dependency on internet connectivity.
- Develop a low-cost and portable assistive solution.

## ✨ Key Features

- **Offline Detection:** Works without internet connectivity after the required model and dependencies are installed.
- **Real-Time Detection:** Identifies objects using a live camera feed.
- **AI-Based Recognition:** Uses the YOLOv8 object detection model.
- **Voice Assistance:** Announces detected object names using Text-to-Speech.
- **Multiple Object Detection:** Identifies multiple objects in a camera frame.
- **Threading:** Allows voice output to run separately from the main detection process.
- **Alert Timing:** Helps control repeated voice announcements.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLOv8 | Real-time object detection |
| Ultralytics | YOLO model implementation |
| OpenCV | Camera access and image processing |
| pyttsx3 | Offline text-to-speech conversion |
| Threading | Separate execution of voice output |
| Time | Alert timing and delay management |
| defaultdict | Storing and counting detected objects |

## ⚙️ Algorithms Used

### 1. YOLOv8 (You Only Look Once)
- Main object detection algorithm.
- Detects multiple objects in a single image.
- Identifies object classes and their locations.
- Provides fast object detection for real-time applications.

### 2. Convolutional Neural Network (CNN)
- YOLOv8 uses convolution-based feature extraction.
- Helps the model identify visual patterns and object features.

### 3. Non-Maximum Suppression (NMS)
- Helps remove overlapping duplicate detection boxes.
- Keeps the most suitable detection for an object.

## 🔄 System Workflow

1. The camera captures the surrounding environment.
2. OpenCV reads the video frames.
3. The captured frames are passed to the YOLOv8 model.
4. The AI model identifies objects in the frames.
5. Object names and confidence information are extracted.
6. Timing logic controls the frequency of voice alerts.
7. The pyttsx3 library converts object names into speech.
8. The user receives voice announcements.

### System Architecture

```text
        Camera Input
             |
             v
       OpenCV Library
             |
             v
       Video Frames
             |
             v
        YOLOv8 Model
             |
             v
      Object Detection
             |
             v
    Extract Object Names
             |
             v
       Alert Timing
             |
             v
       Threading
             |
             v
       pyttsx3 (TTS)
             |
             v
        Voice Alerts
```

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### Step 2: Navigate to the Project Folder

```bash
cd YOUR-REPOSITORY
```

### Step 3: Install Required Libraries

```bash
pip install opencv-python
pip install ultralytics
pip install pyttsx3
```

### Step 4: Download or Place the YOLOv8 Model

Place the pre-trained model file `yolov8n.pt` inside your project directory.

The model must be available locally for offline detection.

### Step 5: Run the Project

```bash
python main.py
```

*Note: Replace `main.py` with your actual Python entry-point filename if it is different.*

## 📂 Project Structure

```text
AI-Offline-Object-Detection/
│
├── main.py
├── yolov8n.pt
├── requirements.txt
├── README.md
│
└── output/
    └── detection_results/
```

*The structure above is a suggested repository layout. Adjust the filenames and folders according to your actual project.*

## 🧪 Example Output

**Input:** Camera captures the surrounding environment.

**Detected Objects:**

```text
Person    - Detected
Bottle    - Detected
Chair     - Detected
```

**Voice Output:**

- "Person detected"
- "Bottle detected"
- "Chair detected"

## 🌟 Advantages

- Does not require internet during normal detection.
- Provides real-time object recognition.
- Offers voice-based assistance.
- Reduces dependency on other people for basic environmental awareness.
- Can be useful in rural areas and locations with limited internet access.

## ⚠️ Limitations

- Detection depends on the objects supported by the trained model.
- Accuracy may be affected by poor lighting.
- Camera quality can affect detection performance.
- Partially hidden objects may not be detected correctly.
- Processing speed depends on the device hardware.

## 🚀 Future Enhancements

- Add distance estimation to identify how far an object is.
- Introduce obstacle detection and warning alerts.
- Add priority-based voice alerts for nearby vehicles and obstacles.
- Support additional languages for voice assistance.
- Optimize the model for mobile and embedded devices.
- Improve navigation assistance for visually impaired users.

## 👨‍💻 Project Information

**Project Title:** AI-Based Offline Object Detection System for Visually Impaired People

**Domain:** Artificial Intelligence / Computer Vision / Deep Learning

**Programming Language:** Python

**Main Algorithm:** YOLOv8

**Project Type:** Assistive Technology

## 📌 Conclusion

The AI-Based Offline Object Detection System provides an intelligent and affordable approach to assisting visually impaired people. By combining real-time object detection with offline voice assistance, the system helps users understand their surroundings without depending on internet connectivity.

This project demonstrates how artificial intelligence and computer vision can be used to develop practical solutions for real-world problems.
