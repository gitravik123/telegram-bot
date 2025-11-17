from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
import os
import logging

logging.basicConfig(level=logging.INFO)
app = Flask(__name__)

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not set!")

application = Application.builder().token(BOT_TOKEN).build()

async def start(update: Update, context):
    await update.message.reply_text("Hi! I'm your echo bot. Send any message!")

async def echo(update: Update, context):
    if update.message and update.message.text:
        await update.message.reply_text(update.message.text)

application.add_handler(CommandHandler("start", start))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'POST':
        try:
            update = Update.de_json(request.get_json(force=True), application.bot)
            application.process_update(update)
        except Exception as e:
            print("Error:", e)
    return "OK", 200

@app.route('/')
def home():
    return "Bot is running! Keep me warm."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)