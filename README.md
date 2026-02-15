# Reminders-AI 🤖📅

A Telegram bot that connects to Google Calendar and lets users retrieve upcoming events directly through chat commands.

This project is being developed in **phases**, with Phase 1 focusing on securely connecting a Telegram bot to Google Calendar and returning a formatted agenda on demand.

---

## 🚀 Features (Phase 1)

- Telegram bot built with **python-telegram-bot**
- Secure environment variable handling using **dotenv**
- Google Calendar integration using a **Service Account**
- `/start` command to confirm bot functionality
- `/agenda` command to fetch and display upcoming calendar events
- Clean, readable event formatting (date + time)

---

## 🧠 How It Works

1. The Telegram bot listens for commands using long polling.
2. When `/agenda` is sent:
   - The bot authenticates with Google Calendar via a service account.
   - It fetches the next 5 upcoming events.
   - Each event is formatted into a readable string.
   - The first event (currently) is sent back to the user via Telegram.
3. Credentials and secrets are kept out of source code using environment variables.

---

## 🛠 Tech Stack

- **Python 3**
- **python-telegram-bot**
- **Google Calendar API**
- **google-api-python-client**
- **dotenv**
- **Service Account Authentication**

---

## 📁 Project Structure (Current)

reminders-ai/
│
├── main.py # Telegram bot entry point
├── test_calendar.py # Google Calendar integration logic
├── .env # Environment variables (not committed)
├── myagent-*.json # Google service account key (not committed)
└── README.md


---

## 🔐 Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/TikiTorch21/reminders-ai.git
cd reminders-ai
