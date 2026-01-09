# Live Civic Complaint Bot 🎙️

A desktop application that records a citizen's voice complaint, transcribes it, and automatically extracts structured civic complaint details using **Google Gemini AI**.

## 🚀 Features
- Voice input via microphone
- Automatic speech-to-text
- AI-powered complaint extraction
- Secure API key handling (no hardcoding)

## 📂 Project Structure
```
civic-complaint-bot/
├── app.py
├── gemini_utils.py
├── .env (not committed)
├── .gitignore
├── requirements.txt
```

## 🔐 API Key Setup
Create a `.env` file:
```
GEMINI_API_KEY=your_api_key_here
```

## ▶️ Run
```
pip install -r requirements.txt
python app.py
```

## ⚠️ Security
Never commit your `.env` file or API keys.

## 📌 Author
Built as an academic / hackathon project.