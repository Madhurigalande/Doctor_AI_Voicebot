# 🤖 Dr_AI_Voicebot – Multimodal AI Doctor Assistant 🎙️  

A smart, interactive voice-based healthcare assistant that mimics doctor–patient conversations using **AI**, **speech recognition**, and **natural language processing (NLP)**.  
Developed as part of my **AI & Big Data Analytics** learning journey, this project demonstrates real-world voice interaction, reasoning, and generative AI integration in healthcare applications.

---

## 📘 Table of Contents

- [✨ Features](#-features)
- [🧠 Project Overview](#-project-overview)
- [🛠️ Tech Stack](#%EF%B8%8F-tech-stack)
- [⚙️ Installation Guide](#%EF%B8%8F-installation-guide)
  - [Installing FFmpeg and PortAudio](#installing-ffmpeg-and-portaudio)
  - [Setting Up a Python Virtual Environment](#setting-up-a-python-virtual-environment)
- [🚀 Running the Application](#-running-the-application)
- [📈 Project Phases](#-project-phases)
- [💡 Future Enhancements](#-future-enhancements)
- [👩‍⚕️ Author](#%EF%B8%8F-author)

---

## ✨ Features

- 🧠 **AI-Driven Doctor Interaction** – Understands medical queries and responds naturally.  
- 🗣️ **Voice Recognition** – Converts patient speech into text using automatic speech recognition.  
- 🧍‍♀️ **Patient Simulation** – Mimics patient–doctor consultation flow.  
- 🗯️ **Doctor Voice Response** – Converts text output to speech for a complete voice conversation.  
- 💬 **Gradio Interface** – User-friendly web interface to interact with the AI Doctor.  
- 🔐 **Modular Architecture** – Each phase of the project is designed independently for scalability.  

---

## 🧠 Project Overview

The **Dr_AI_Voicebot** aims to simulate intelligent medical conversations where patients can verbally describe symptoms, and the AI responds like a human doctor.  
This project integrates multiple technologies to build an interactive and accessible healthcare experience — ideal for learning AI pipelines that combine **speech, NLP, and reasoning**.

---

## 🛠️ Tech Stack

| Category | Tools & Technologies |
|-----------|----------------------|
| **Programming Language** | Python 3.11 |
| **Libraries** | SpeechRecognition, PyAudio, Gradio, OpenAI API |
| **Audio Tools** | FFmpeg, PortAudio |
| **Environment Management** | Pipenv / venv / Conda |
| **Interface** | Gradio Web UI |
| **Platform Compatibility** | macOS, Linux, Windows |

---

## ⚙️ Installation Guide

### 🎧 Installing FFmpeg and PortAudio

#### 🪄 macOS
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
brew install ffmpeg portaudio
```

#### 🐧 Linux (Debian/Ubuntu)
```bash
sudo apt update
sudo apt install ffmpeg portaudio19-dev
```

#### 🪟 Windows
1. **Download FFmpeg**  
   - Visit [FFmpeg Downloads](https://ffmpeg.org/download.html)  
   - Download the latest *Windows static build* and extract to `C:\ffmpeg`  
   - Add `C:\ffmpeg\bin` to the **PATH** environment variable  
2. **Install PortAudio**  
   - Download from [PortAudio Downloads](http://www.portaudio.com/download.html)  
   - Follow the setup instructions on the site  

---

### 🧩 Setting Up a Python Virtual Environment

#### 🐍 Using Pipenv
```bash
pip install pipenv
pipenv install
pipenv shell
```

#### 📦 Using pip & venv
```bash
python -m venv venv
# macOS/Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
pip install -r requirements.txt
```

#### 🧠 Using Conda
```bash
conda create --name dr_ai_voicebot python=3.11
conda activate dr_ai_voicebot
pip install -r requirements.txt
```

---

## 🚀 Running the Application

Once all dependencies are installed, activate your environment and run the following phases:

| Phase | Description | Command |
|-------|--------------|----------|
| 🧠 **Phase 1: Brain of the Doctor** | Core logic and reasoning | `python brain_of_the_doctor.py` |
| 🗣️ **Phase 2: Voice of the Patient** | Captures and processes patient’s speech | `python voice_of_the_patient.py` |
| 🩺 **Phase 3: Voice of the Doctor** | Generates doctor’s voice output | `python voice_of_the_doctor.py` |
| 💻 **Phase 4: Gradio UI** | Launches interactive web interface | `python gradio_app.py` |

---

## 📈 Project Phases

1. **Phase 1 – Brain of the Doctor** 🧠  
   - NLP-based processing and response generation.

2. **Phase 2 – Voice of the Patient** 🎙️  
   - Converts voice input into text using speech recognition.

3. **Phase 3 – Voice of the Doctor** 🗯️  
   - Converts AI text responses back into human-like speech.

4. **Phase 4 – Gradio App** 💻  
   - Combines all modules into a single, interactive web interface.

---

## 💡 Future Enhancements

- 🤖 Integration with **LLMs** (e.g., GPT, Claude) for deeper medical reasoning  
- 🧾 Maintain **patient conversation history** in a local database  
- 🌍 Add **multilingual support** for wider accessibility  
- 🩺 Enable **symptom-based diagnosis suggestion**  
- 🧱 Containerize the project using **Docker** for deployment  

---


**Madhuri Galande**  
📧 [madhurigalande8@gmail.com](mailto:madhurigalande8@gmail.com)  
💼 [LinkedIn](https://www.linkedin.com/in/madhuri-galande-0554a8218/)  
🌐 [Portfolio](https://madhurianalytics8.netlify.app/)  

---

> 💬 *“Where Artificial Intelligence meets Empathy — Dr_AI_Voicebot bridges the gap between data and care.”*
