import os
import telebot

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحبا بك! البوت يعمل بنجاح.")

@bot.message_handler(commands=['status'])
def status(message):
    bot.reply_to(message, "البوت يعمل بشكل طبيعي.")

print("Bot is running...")
bot.infinity_polling()