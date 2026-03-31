# LLM SMS Chat API 🚀

A FastAPI-based backend that integrates an LLM with SMS messaging to create an intelligent conversational system.

This project receives incoming SMS messages, processes them using an LLM, replies automatically, and displays the full conversation in a live dashboard.

---

## 🔥 Features

* 📩 Receive inbound SMS messages (via webhook)
* 🤖 Generate AI responses using an LLM
* 📤 Send replies back to users
* 📊 Live dashboard to monitor conversations
* 🔄 Auto-refreshing UI for real-time updates
* 🧠 Simple conversation logging (in-memory)

---

## 🛠 Tech Stack

* Python
* FastAPI
* Uvicorn
* LLM API (OpenAI)
* HTML (basic dashboard)

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:

* API Docs: http://127.0.0.1:8000/docs
* Dashboard: http://127.0.0.1:8000/dashboard

---

## 📡 Endpoints

### POST /sms

Receives incoming SMS messages and replies using the LLM.

### GET /dashboard

Displays all inbound and outbound messages in a simple web UI (auto-refresh every 5 seconds).

---

## 🧪 Example Flow

1. User sends SMS
2. API receives message
3. LLM generates response
4. Reply is sent back
5. Conversation appears in dashboard

---

## 🔐 Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## ⚠️ Notes

* `.env` is ignored via `.gitignore` for security
* Messages are stored in memory (not persistent)

---

## 🚀 Future Improvements

* Add database (SQLite/PostgreSQL)
* Conversation memory per user
* Chat-style UI (like WhatsApp)
* Authentication & API keys
* Deployment (Render / Railway / AWS)

---

## 💡 Inspiration

This project mimics real-world messaging + AI systems like those built with Twilio and modern AI platforms.

---

Built as part of backend + AI integration practice.
