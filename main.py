from telegram import Update
from telegram.ext import ContextTypes, ApplicationBuilder, CommandHandler, filters, MessageHandler
from config import bot_token, api_key
import requests


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("/start command")

async def h(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    parts = text.split()


    if len(parts) != 3:
        await update.message.reply_text("format USD UAH 100")
        return

    from_currency = parts[0].upper()
    to_currency = parts[1].upper()
    try:
        amount = float(parts[2])
    except ValueError:
        await update.message.reply_text("it must be a number")
        return

    url = f"https://v6.exchangerate-api.com/v6/{api_key}/latest/{from_currency}"
    response = requests.get(url)
    data = response.json()

    if to_currency not in data["conversion_rates"]:
        await update.message.reply_text("Валюти нема в списку!")
        return

    rate = data["conversion_rates"][to_currency]
    result = round(float(amount) * rate,2)

    await update.message.reply_text(f"from: {from_currency}\nto: {to_currency}\namount: {amount}\nresult: {result}")

app = ApplicationBuilder().token(bot_token).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), h))

app.run_polling()