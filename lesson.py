import telebot
from telebot import types
bot = telebot.TeleBot('8607034484:AAEPQDgy8Uyu1vUrshfGscIQ088XLI551mc')
@bot.message_handler(commands=['psix'])
def psix_handler(message):
    markup = types.ReplyKeyboardMarkup()
    btn1 = types.KeyboardButton('BMW')
    btn2 = types.KeyboardButton('AUDI')
    btn3 = types.KeyboardButton('HONDA')
    btn4 = types.KeyboardButton('FIT')
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, message.text, reply_markup=markup)


bot.polling(none_stop=True)
