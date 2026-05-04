import telebot

TOKEN = "7740016649:AAGlPBZpAkkGVzUNxiQZyO_vGLmH4R-NI2Q"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Salom! Bot ishlayapti")

bot.polling()
