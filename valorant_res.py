import win32api
import win32con
import telebot
from telebot import types
import os
from dotenv import load_dotenv


load_dotenv()


TOKEN = os.getenv('BOT_TOKEN')
if not TOKEN:
    raise ValueError('BOT_TOKEN не найден в .env')

bot = telebot.TeleBot(TOKEN)


def set_resolution(width: int, height: int, bits_per_pel: int=32):
    devmode = win32api.EnumDisplaySettings(None, win32con.ENUM_CURRENT_SETTINGS)
    devmode.PelsWidth = width                                                         # set resoliton func
    devmode.PelsHeight = height
    devmode.BitsPerPel = bits_per_pel
    devmode.Fields = (
        win32con.DM_PELSWIDTH | win32con.DM_BITSPERPEL | win32con.DM_PELSHEIGHT
    )
    result = win32api.ChangeDisplaySettings(devmode, 0)
    return result == win32con.DISP_CHANGE_SUCCESSFU

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    bt1 = '1920x1200'
    bt2 = '1200x1200'
    markup.add(bt1, bt2)
    bot.send_message(message.chat.id, 'menu', reply_markup=markup)





@bot.message_handler(func=lambda message: message.text in ['1920x1200'])
def change_1920x1200(message):
    set_resolution(1920, 1200)
    bot.send_message(message.chat.id, 'Успешно братан)🚀')



@bot.message_handler(func=lambda message: message.text in ['1200x1200'])
def change_1920x1200(message):
    set_resolution(1200, 1200)
    bot.send_message(message.chat.id, 'Успешно братан)🚀')


bot.infinity_polling()