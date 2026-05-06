import telebot
import os

TOKEN = os.getenv("8713843724:AAEjvXTCL0722ntcdclyGA9ylF18fIbPclo")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "Hello! I'm alive 🚀")

bot.infinity_polling()
