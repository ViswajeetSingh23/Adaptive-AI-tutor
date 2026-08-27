# 🧠 Adaptive AI Study Assistant

An AI-powered study assistant that adapts the learning experience based on a student's **emotions, performance, and learning behavior**.

The system uses webcam-based emotion detection, adaptive difficulty, retrieval-augmented generation (RAG), and large language models to provide a more personalized learning experience.

---

## 🚀 Project Overview

Traditional learning systems generally provide the same content and difficulty to every student.

**Adaptive AI Study Assistant** aims to make learning more personalized by continuously analyzing the student's interaction and adapting the teaching approach.

### Core idea

```text
Student
   ↓
Webcam / Interaction
   ↓
Emotion Detection
   ↓
Student State
   ↓
Performance Analysis
   ↓
Adaptive Decision
   ↓
Study Material / RAG
   ↓
AI-generated Explanation
   ↓
Difficulty Adjustment
   ↓
Personalized Learning
```

---

## ✨ Features

* 🎭 **Emotion Detection** using FER and computer vision
* 📷 **Real-time Webcam Analysis**
* 🎯 **Adaptive Difficulty Adjustment**
* 🧠 **Student State Detection**
* 📚 **Study Material Retrieval**
* 🔎 **RAG-based Learning**
* 🤖 **AI-generated Explanations**
* 📊 **Session Performance Tracking**
* 🔄 **Adaptive Teaching Strategy**
* 🧪 Modular architecture for future experimentation

---

## 🏗️ Project Structure

```text
adaptive_ai_tutor/
│
├── data/
│   └── study_material/
│       ├── notes.txt
│       └── study materials
│
├── old_versions/
│   ├── adaptive_engine.py
│   ├── camera_test.py
│   ├── difficulty_manager.py
│   ├── emotion_detector.py
│   ├── emotion_service.py
│   ├── fer_camera_test.py
│   ├── main.py
│   ├── questions.py
│   ├── quiz.py
│   ├── realtime_adaptation.py
│   └── session_tracker.py
│
├── src/
│   ├── ai_tutor.py
│   ├── document_loader.py
│   ├── emotion_detector.py
│   └── main.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🧩 System Architecture

The project is being developed as a modular AI pipeline.

### 1. Emotion Detection

The webcam captures the student's facial expressions and the emotion detection module estimates the student's current emotional state.

Example states include:

* Happy
* Neutral
* Sad
* Angry
* Fear
* Surprise

---

### 2. Student State

The detected emotion is combined with learning performance to estimate the student's current state.

For example:

```text
High accuracy + positive emotion
        ↓
Student is engaged
        ↓
Increase difficulty
```

or:

```text
Low accuracy + negative emotion
        ↓
Student may be struggling
        ↓
Reduce difficulty / provide explanation
```

---

### 3. Adaptive Engine

The adaptive engine determines how the tutor should respond.

Possible actions include:

```text
increase_difficulty
decrease_difficulty
maintain_difficulty
provide_explanation
```

---

### 4. RAG / Study Material

Relevant information can be retrieved from the student's study material before generating an explanation.

```text
Question
   ↓
Retrieve relevant content
   ↓
Context
   ↓
AI Tutor
   ↓
Explanation
```

This helps the tutor generate answers grounded in the provided learning material.

---

### 5. AI Tutor

The AI tutor generates explanations and learning responses based on:

* Student question
* Retrieved study material
* Current difficulty
* Student performance
* Emotional state

---

## 🛠️ Technologies

| Technology  | Purpose                              |
| ----------- | ------------------------------------ |
| Python 3.11 | Core programming language            |
| OpenCV      | Webcam and computer vision           |
| FER         | Facial emotion recognition           |
| TensorFlow  | Machine learning backend             |
| RAG         | Retrieval-based learning             |
| LLM         | AI-generated explanations            |
| Git         | Version control                      |
| GitHub      | Collaboration and repository hosting |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ViswajeetSingh23/Adaptive-AI-tutor.git
cd Adaptive-AI-tutor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\activate
```

You should see:

```text
(.venv)
```

at the beginning of your terminal.

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Activate the virtual environment first:

```powershell
.venv\Scripts\activate
```

Then run the main application:

```bash
python src/main.py
```

> The project is currently under active development, so the exact execution flow may change as additional components are integrated.

---

## 🌿 Git Workflow

This project uses separate branches for development.

```text
main
  │
  └── development
        │
        ├── feature/your-feature
        │
        └── feature/contributor-feature
```

### Recommended workflow

Create a feature branch:

```bash
git checkout development
git pull
git checkout -b feature/your-feature
```

After making changes:

```bash
git add .
git commit -m "Add your feature"
git push -u origin feature/your-feature
```

Then create a Pull Request into `development`.

---

## 👥 Collaboration

The repository supports collaborative development.

Contributors should:

1. Create a feature branch.
2. Make their changes.
3. Commit their changes.
4. Push the feature branch.
5. Open a Pull Request.
6. Merge into `development` after review and testing.

The `main` branch is reserved for stable versions.

---

## 🔮 Future Improvements

Planned improvements include:

* [ ] Real-time emotion-aware teaching
* [ ] Reinforcement learning-based adaptation
* [ ] Improved RAG pipeline
* [ ] Better study-material processing
* [ ] Personalized learning profiles
* [ ] More accurate student-state estimation
* [ ] Real-time feedback dashboard
* [ ] Learning progress visualization
* [ ] Improved question generation
* [ ] Multi-subject support
* [ ] Better AI tutor conversations
* [ ] Web-based user interface

---

## 🎯 Goal

The ultimate goal is to create an intelligent learning assistant that can understand **how a student is learning**, not just **what a student is answering**.

By combining emotional state, performance, retrieval systems, and AI, the system aims to provide a more adaptive and personalized learning experience.

---

## 📌 Project Status

**🚧 Active Development**

The project is currently being developed and individual components are being integrated into the complete adaptive learning pipeline.

---

## 📄 License

License information will be added as the project develops.
