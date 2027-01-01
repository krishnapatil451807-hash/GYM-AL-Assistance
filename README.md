# 🏋️ AI Gym Trainer

An AI-powered fitness monitoring and exercise assistance platform that combines computer vision, pose estimation, and intelligent movement analysis to support real-time workout tracking and exercise feedback.

---

## 📌 About the Project

**AI Gym Trainer** is a computer-vision-based fitness application designed to assist users during workout sessions through automated movement analysis.

The platform focuses on:

- **Exercise Recognition** — Identifying supported workout exercises using visual movement analysis.
- **Pose Estimation** — Detecting human body landmarks to understand exercise movements.
- **Automatic Repetition Counting** — Tracking completed exercise repetitions based on movement stages.
- **Exercise Form Analysis** — Evaluating body posture and identifying incorrect movement patterns.
- **Real-Time Feedback** — Providing exercise-related guidance based on movement analysis.
- **Workout Monitoring** — Offering an interactive environment for tracking workout sessions.
- **User Authentication** — Managing user access and sessions, where implemented.
- **Workout Data Management** — Managing exercise-related information and progress, where implemented.

---

## 🛠️ Tech Stack

- **Programming Language:** Python
- **Frontend / Application Interface:** Streamlit
- **Computer Vision:** Project-configured computer vision libraries
- **Pose Estimation:** Project-configured pose detection models
- **AI / ML:** Machine learning and movement analysis components
- **Frontend Landing Page:** HTML, CSS, JavaScript
- **Development Environment:** VS Code, Python Virtual Environment

---

## 📦 Module Status

| Module | Scope | Status |
| :--- | :--- | :--- |
| **1. Core Architecture** | Base exercise class, shared exercise properties and common methods 
| **2. Exercise Detection** | Exercise-specific movement detection and processing 
| **3. Vision Processing** | Camera input, pose estimation and landmark extraction 
| **4. Repetition Tracking** | Exercise stage management and repetition counting
| **5. AI Coaching** | Exercise guidance and feedback generation 
| **6. Authentication** | User login and session management 
| **7. Persistence** | Workout-related data management
| **8. Application Interface** | User interaction and workout monitoring interface 

*The module table describes the project organization. Mark a module as implemented only after verifying its actual functionality.*

---

## 🏗️ System Architecture

The application follows a modular architecture in which different components handle exercise processing, vision analysis, workout tracking, and user interaction.

```text
             USER
               |
               v
       APPLICATION UI
               |
               v
       CAMERA / VIDEO INPUT
               |
               v
       VISION PROCESSING
               |
               v
        POSE ESTIMATION
               |
               v
       EXERCISE DETECTION
               |
          +----+----+
          |         |
          v         v
      REP COUNT   FORM CHECK
          |         |
          +----+----+
               |
               v
        FEEDBACK SYSTEM
               |
               v
        WORKOUT DISPLAY
```


---

## 🚀 Quick Start (Local Development)

### 1. Prerequisites

- Python 3.x
- pip
- Git
- VS Code or another Python IDE
- Webcam 

### 2. Install Dependencies

```powershell
cd "Main App"
pip install -r requirements.txt
```

### 3. Start Application

```powershell
streamlit run main.py
```

---

## 🧠 Core Processing Workflow

1. Capture visual input from the camera.
2. Process the incoming video frames.
3. Detect human body landmarks.
4. Analyze body positions and joint angles.
5. Identify the supported exercise movement.
6. Determine exercise stages.
7. Track completed repetitions.
8. Evaluate exercise form.
9. Generate relevant feedback.
10. Display workout information through the application interface.

---

## 🔮 Future Enhancements

- Support for additional exercise categories.
- More accurate posture evaluation.
- Personalized workout recommendations.
- Workout history and performance analytics.
- Advanced movement classification.
- Fitness progress visualization.
- Mobile application support.

---

## 📄 Documentation

Additional technical documentation can be maintained in the `docs/` directory:

- **Core Architecture** — Base exercise class and shared functionality.
- **Vision Processing** — Camera input and pose estimation workflow.
- **Exercise Detection** — Exercise-specific detection logic.
- **Tracking System** — Repetition counting and exercise stages.
- **Coaching System** — Feedback generation and workout guidance.

---
## 🐛 Troubleshooting

| Problem | Possible Solution |
|---|---|
| Camera not detected | Check camera permissions and device availability |
| Module not found | Install dependencies in the active virtual environment |
| Application not starting | Verify the entry-point file and configuration |
| Incorrect repetition count | Check exercise detection and stage transition logic |
| Pose detection issues | Improve lighting and camera positioning |

---

## 🔐 Privacy & Security

Camera permissions and user information should be handled according to the application's configured privacy and security mechanisms. Sensitive configuration values should be stored outside the source code.

---

## 📚 Detailed Documentation

- **[Backend Documentation](docs/backend.md)** — Package structure, detectors & thresholds, auth/password hashing, SQLite persistence, voice coaching, and test commands.
- **[Frontend Documentation](docs/frontend.md)** — Streamlit screens (login, planner, live camera workout), WebRTC flow, metrics/history UI, and run commands.

## 📌 Project Information

**Project:** AI Gym Trainer

**Category:** Artificial Intelligence | Computer Vision | Fitness Technology

**Application Type:** AI-Assisted Fitness Monitoring System

---

*Transforming traditional workout monitoring into an intelligent, computer-vision-assisted fitness experience.*


