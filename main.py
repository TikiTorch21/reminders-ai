import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)
from test_calendar import fetch_calendar_events
from utils.ollama_utils import format_events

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
    # 1. Fetch the raw list
    events_list = fetch_calendar_events()

    # 2. Format
    if isinstance(events_list, list) and len(events_list) > 0:
        final_message = format_events(events_list)
    else:
        final_message = "📅 **No upcoming events found.**"

    # 3. Send
    # Using Markdown (Standard) is safest for bold/code blocks.
    await update.message.reply_text(
        final_message,
        parse_mode="Markdown" 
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
