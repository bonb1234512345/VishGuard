# 🛡️ VishGuard
## Voice Pattern & Call Behavior Analyzer for Social Engineering Attack Prevention

VishGuard is an AI-powered system designed to detect **vishing (voice phishing)** and social engineering attacks by analyzing **voice characteristics, speech content, and behavioral patterns** in phone calls.

This project was built and demonstrated during a hackathon to address the growing threat of scam calls impersonating bank officials, executives, and support agents.

---

## 🚨 Problem Statement

Social engineering attacks via phone calls are increasing rapidly. Attackers exploit:

- Urgency and fear
- Authority impersonation (bank, police, company executives)
- Requests for OTPs, credentials, or sensitive information

Traditional spam detection systems fail to analyze **voice behavior and intent**.

---

## 💡 Solution Overview

VishGuard analyzes:

- 🎙️ Voice patterns (tone, energy, anomalies)
- 📝 Speech content (keywords, intent, risk phrases)
- 📊 Behavioral indicators (urgency, authority abuse)

It assigns a **risk score** and classifies calls as:

- LOW RISK
- MEDIUM RISK
- HIGH RISK

---

## 🧠 System Architecture
Audio Call (.wav)
↓
Speech-to-Text (Vosk)
↓
NLP Risk Analyzer
↓
Voice Pattern Analyzer
↓
Risk Engine
↓
Dashboard / API Alerts

---

## ✨ Key Features

- 🎧 Offline Speech-to-Text using Vosk
- 🧠 NLP-based intent detection (OTP, password, bank fraud keywords)
- 🔊 Voice anomaly & energy analysis
- ⚠️ Final risk scoring engine
- 🌐 REST API using FastAPI
- 📊 Interactive dashboard using Streamlit

---

## 🛠️ Tech Stack

- Python 3.7+
- Vosk – Speech Recognition
- Librosa – Voice analysis
- FastAPI – Backend API
- Streamlit – Dashboard
- Git & GitHub

---

## 📁 Project Structure
vishguard/
│
├── app.py # FastAPI backend
├── main.py # Core pipeline runner
├── dashboard.py # Streamlit dashboard
├── speech_to_text.py # Audio transcription
├── nlp_analyzer.py # Text-based scam detection
├── voice_analyzer.py # Voice pattern analysis
├── risk_engine.py # Final risk scoring
├── vosk-model-small-en-us-0.15/
├── .gitignore
└── README.md

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/VishGuard.git
cd VishGuard

2️⃣ Create & activate virtual environment
python -m venv venv
venv\Scripts\activate

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run core analysis
python main.py

5️⃣ Run API server
uvicorn app:app --reload
API Docs:
http://127.0.0.1:8000/docs

6️⃣ Run dashboard
streamlit run dashboard.py

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Run core analysis
python main.py

5️⃣ Run API server
uvicorn app:app --reload

API Docs:
http://127.0.0.1:8000/docs

6️⃣ Run dashboard
streamlit run dashboard.py

📊 Sample Output
TRANSCRIBED TEXT:
Your bank account will be blocked. Share OTP immediately.

TEXT RISK SCORE: 3
VOICE RISK SCORE: 4
FINAL RISK SCORE: 7
FINAL RISK LEVEL: HIGH RISK

🚀 Future Enhancements
Deepfake voice detection
Speaker fingerprinting
Live VoIP / call-center integration
Mobile app for end users
SOC & law-enforcement APIs

👤 Author
Ansh Kumar Singh
Computer Science Student | AI & Security Enthusiast

📜 License
This project is for educational and hackathon purposes.





