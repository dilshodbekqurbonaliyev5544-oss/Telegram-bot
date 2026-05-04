import telebot

TOKEN = "7740016649:AAHLywCvpbVH7otFpsTvQ4UJ2rtLCvugk-8"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Salom! Bot ishlayapti")

bot.polling()￼Enter
