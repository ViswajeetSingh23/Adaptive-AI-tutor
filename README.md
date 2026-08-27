# Adaptive AI Study Assistant

An AI-powered study assistant designed to provide a personalized learning experience by adapting to a student's **emotional state, performance, and learning behavior**.

The project combines **facial emotion recognition, adaptive learning, retrieval-augmented generation (RAG), and AI-generated explanations** to create an intelligent study assistant.

---

## Project Overview

Traditional learning systems generally provide the same content and difficulty to every student.

The **Adaptive AI Study Assistant** aims to make learning more personalized by analyzing the student's emotional state and performance and using this information to adapt the learning experience.

### Core Concept

```text
Student
   |
   v
Webcam / Interaction
   |
   v
Emotion Detection
   |
   v
Student State
   |
   v
Performance Analysis
   |
   v
Adaptive Decision
   |
   v
Study Material / RAG
   |
   v
AI-generated Explanation
   |
   v
Difficulty Adjustment
   |
   v
Personalized Learning
```

---

## Planned Features

* Facial Emotion Detection
* Real-time Webcam Analysis
* Student State Detection
* Adaptive Difficulty Adjustment
* Study Material Retrieval
* Retrieval-Augmented Generation (RAG)
* AI-generated Explanations
* Student Performance Tracking
* Adaptive Teaching Strategies
* Modular AI architecture

---

## Project Structure

```text
adaptive_ai_tutor/
|
├── data/
│   └── study_material/
│       ├── notes.txt
│       └── study materials
|
├── old_versions/
│   ├── adaptive_engine.py
│   ├── camera_test.py
│   ├── camera_window_test.py
│   ├── difficulty_manager.py
│   ├── emotion_detector.py
│   ├── emotion_service.py
│   ├── fer_camera_test.py
│   ├── main.py
│   ├── questions.py
│   ├── quiz.py
│   ├── realtime_adaptation.py
│   └── session_tracker.py
|
├── src/
│   ├── ai_tutor.py
│   ├── document_loader.py
│   ├── emotion_detector.py
│   └── main.py
|
├── .gitignore
├── requirements.txt
└── README.md
```

---

## System Architecture

The project is being developed as a modular AI system.

### 1. Emotion Detection

The system uses the student's webcam to capture facial expressions and estimate their emotional state.

Potential emotions include:

* Happy
* Neutral
* Sad
* Angry
* Fear
* Surprise

The detected emotion can be used as one of the inputs for determining how the tutor should interact with the student.

---

### 2. Student State

The system combines information such as:

* Emotional state
* Question-answer performance
* Accuracy
* Learning behavior

to estimate the student's current learning state.

For example:

```text
High accuracy + positive emotion
          |
          v
       Engaged
          |
          v
 Increase difficulty
```

Another example:

```text
Low accuracy + negative emotion
          |
          v
 Student may be struggling
          |
          v
Reduce difficulty / provide explanation
```

---

### 3. Adaptive Learning

The adaptive component determines how the learning experience should change based on the student's current state.

Possible actions include:

```text
increase_difficulty
decrease_difficulty
maintain_difficulty
provide_explanation
```

The long-term goal is to develop this component into a more intelligent adaptive decision-making system.

---

### 4. RAG / Study Material

The system is designed to retrieve relevant information from provided study materials before generating an explanation.

```text
Student Question
       |
       v
Retrieve Relevant Content
       |
       v
Relevant Context
       |
       v
AI Tutor
       |
       v
Personalized Explanation
```

This approach helps ground AI-generated responses in the student's study material.

---

### 5. AI Tutor

The AI tutor will generate explanations and learning responses based on information such as:

* Student question
* Retrieved study material
* Current difficulty
* Student performance
* Emotional state

The goal is to make explanations more appropriate for the student's current learning situation.

---

## Technologies

| Technology  | Purpose                      |
| ----------- | ---------------------------- |
| Python 3.11 | Core programming language    |
| OpenCV      | Webcam and computer vision   |
| FER         | Facial emotion recognition   |
| TensorFlow  | Machine learning backend     |
| RAG         | Study-material retrieval     |
| LLM         | AI-generated explanations    |
| Git         | Version control              |
| GitHub      | Repository and collaboration |

---

## Installation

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

For Windows PowerShell:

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

## Running the Project

Activate the virtual environment:

```powershell
.venv\Scripts\activate
```

Then run the current main application:

```bash
python src/main.py
```

> The project is currently under active development, so the execution flow may change as additional components are integrated.

---

## Study Materials

Study materials are stored inside:

```text
data/study_material/
```

These materials are intended to provide the knowledge base for the future RAG pipeline.

---

## Git and Collaboration

The project is hosted on GitHub and supports collaborative development.

The repository currently contains:

```text
main
development
```

The `development` branch is being used for ongoing development, while `main` represents the primary stable branch.

As the project grows, contributors will work on separate branches and submit changes for review before they are merged.

---

## Future Improvements

* [ ] Complete real-time emotion-aware teaching
* [ ] Integrate reinforcement learning for adaptive decisions
* [ ] Build the complete RAG pipeline
* [ ] Improve study-material processing
* [ ] Integrate an LLM for personalized explanations
* [ ] Improve student-state estimation
* [ ] Add personalized learning profiles
* [ ] Add question generation
* [ ] Add learning progress visualization
* [ ] Build a real-time student dashboard
* [ ] Support multiple subjects
* [ ] Improve emotion detection reliability
* [ ] Develop a web-based interface

---

## Project Goal

The ultimate goal is to build an intelligent study assistant that understands **how a student is learning**, rather than simply checking whether an answer is correct.

By combining:

```text
Emotion
   +
Performance
   +
Study Material
   +
AI
   +
Adaptive Learning
```

the system aims to provide a more **personalized, responsive, and effective learning experience**.

---

## Current Status

**Active Development**

The initial project structure, emotion-detection components, adaptive-learning components, study materials, and GitHub repository have been established.

The individual components are currently being developed and integrated into the complete Adaptive AI Study Assistant.

---

## Contributors

This project is being developed collaboratively.

Contributors will be added as development progresses.

---

## License

License information will be added as the project develops.
