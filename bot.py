
# bot.py example for Heroku webhook
from telegram.ext import ApplicationBuilder
import os
from flask import Flask, request

TOKEN = os.getenv("BOT_TOKEN")
APP_URL = os.getenv("APP_URL")

app = Flask(__name__)
application = ApplicationBuilder().token(TOKEN).build()

@app.route(f"/{TOKEN}", methods=["POST"])
def webhook():
    update = request.get_json()
    application.update_queue.put_nowait(update)
    return "OK"

@app.route("/")
def home():
    return "Bot is running!"

if __name__ == "__main__":
    application.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        webhook_url=f"{APP_URL}/{TOKEN}"
    )
