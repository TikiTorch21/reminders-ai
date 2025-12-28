import asyncio
import os
from dotenv import load_dotenv
from telegram import Bot

load_dotenv()

CHAT_ID = 8462648085
BOT_TOKEN = "8376373464:AAGtX6f3Aj1s6i8XHVotbDXS4Gz61XtiaHU"
async def main():
    bot = Bot(token=BOT_TOKEN)
    await bot.send_message(
        chat_id=CHAT_ID,
        text="Hello! Your bot is working 🚀"
    )

asyncio.run(main())
