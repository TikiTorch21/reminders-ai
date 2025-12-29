import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)
from test_calendar import fetch_calendar_events

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("Bot token not found!")

# -------- Command handlers --------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! Your bot is working 🚀"
    )

async def agenda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    final_text = fetch_calendar_events()
    await update.message.reply_text(
        # "📅 Agenda command received."
        f"{final_text[0]}"
    )

# -------- Main --------

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("agenda", agenda))

    print("Bot is running and listening for commands...")
    app.run_polling()

if __name__ == "__main__":
    main()
