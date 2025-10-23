
#THE BOT IS NOT FINISHED

import telebot
import random
import requests
from bs4 import BeautifulSoup

bot = telebot.TeleBot('')

user_data = {}

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(message.chat.id, """
Привет! 👋
Я бот, который поможет тебе придумать, чем заняться, когда скучно! 
Напиши /functions, чтобы узнать, что я умею 😉
""")


@bot.message_handler(commands=['functions'])
def show_functions(message):
    bot.send_message(message.chat.id, """
Вот что я умею:
🎲 /idea - получить случайную идею, чем заняться
🌐 /parse - пример парсинга сайта с идеями
""")


@bot.message_handler(commands=['idea'])
def idea_message(message):
    bot.send_message(message.chat.id, """
Привет! 👋 Я помогу тебе придумать, чем заняться, когда скучно!
Давай начнем!
На сколько ты хочешь идею?
👉 Напиши: 'на несколько часов', 'на день' или 'на неделю'.""")
    
    user_data[message.chat.id] = {}


@bot.message_handler(func=lambda message: message.text.lower() in ['на несколько часов', 'на день', 'на неделю'])
def ask_weather(message):
    user_data[message.chat.id]['duration'] = message.text.lower()
    bot.send_message(message.chat.id, "Понял 👍 А погода у тебя хорошая или плохая?")


@bot.message_handler(func=lambda message: message.text.lower() in ['хорошая', 'плохая'])
def ask_company(message):
    user_data[message.chat.id]['weather'] = message.text.lower()
    bot.send_message(message.chat.id, "А ты один или с друзьями?")


@bot.message_handler(func=lambda message: message.text.lower() in ['один', 'одна', 'с друзьями'])
def show_idea(message):
    user_data[message.chat.id]['company'] = message.text.lower()
    duration = user_data[message.chat.id]['duration']
    weather = user_data[message.chat.id]['weather']
    company = user_data[message.chat.id]['company']

    # Логика подбора идеи
    if weather == 'плохая' and company in ['один', 'одна']:
        ideas = ["Посмотри фильм 🎬", "Почитай книгу 📚", "Попробуй новое хобби 🎨"]
    elif weather == 'плохая' and company == 'с друзьями':
        ideas = ["Поиграйте настольные игры 🎲", "Устройте вечер фильмов 🎥", "Приготовьте что-то вместе 🍕"]
    elif weather == 'хорошая' and company in ['один', 'одна']:
        ideas = ["Сходи на прогулку 🚶‍♀️", "Сделай фото-прогулку 📸", "Прокатись на велосипеде 🚴‍♀️"]
    else:
        ideas = ["Погуляйте с друзьями 🌳", "Поиграйте в футбол ⚽", "Сходите за мороженым 🍦"]

    idea = random.choice(ideas)
    bot.send_message(message.chat.id, f"Вот идея для тебя: {idea}")

bot.infinity_polling
