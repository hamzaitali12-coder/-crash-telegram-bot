import os
import telebot

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحبا بك! بوت CrashSignalDZ2026 جاهز.")

@bot.message_handler(commands=['status'])
def status(message):
    bot.reply_to(message, "البوت يعمل، لكن لا يملك بعد مصدر بيانات Crash.")

bot.infinity_polling()