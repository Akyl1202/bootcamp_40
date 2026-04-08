import telebot
from telebot import types

bot = telebot.TeleBot("8767274665:AAHl_ldmCVnM7bmdJm62jcxme6zAOe6Ng1w")

@bot.message_handler(commands=['help'])
def help_handler(message):
    max = f'ден соолугун жакшыбы {message.from_user.first_name}'
    bot.send_message(message.chat.id, max)




@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup()
    btn1 = types.KeyboardButton('Нурлан Насип')
    btn2 = types.KeyboardButton('shakira')
    btn3 = types.KeyboardButton('Eminem')
    markup.add(btn1, btn2, btn3)
    bot.send_message(message.chat.id,text='саламатсызбы',reply_markup=markup)

# @bot.message_handler(content_types=['text'])
# def text_message(message):
#     markup = types. InlineKeyboardButton('shakira')
#     btn1 = types.KeyboardButton('vaka')
#     bot.send_message(message.chat.id,text='все отлично',reply_markup=markup)

# @bot.message_handler(content_types=['text'])
# def text_message(message):
#     markup = types.ReplyKeyboardMarkup()
#     btn1 = types.KeyboardButton('Akyl')
#     btn2 = types.KeyboardButton('Asan')
#     btn3 = types.KeyboardButton('Adyl')
#     markup.add(btn1, btn2, btn3)
#     bot.send_message(message.chat.id,text='баары жакшы',reply_markup=markup


@bot.message_handler(content_types=['text'])
def set_uer_text(message):
    if message.text == 'Hi':
        bot.send_message(message.chat.id,'Hi my name is Akyl')
    elif message.text == 'Pic':
        photo = open('media/img/99px_ru_wallpaper_367809_zelenaja_dolina_s_nebolshimi_derevnjami_i_izvivaushejsja_rekoj.jpg', 'rb')
        bot.send_photo(message.chat.id, photo)






















bot.polling(none_stop=True)


















