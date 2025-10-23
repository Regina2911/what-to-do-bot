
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

    ideas = []

    if duration == 'на несколько часов':
        if weather == 'плохая' and company in ['один', 'одна']:
            ideas = ["Посмотри короткий фильм 🎬", "Почитай пару глав книги 📚", "Попробуй новое хобби 🎨"]
        elif weather == 'плохая' and company == 'с друзьями':
            ideas = ["Поиграйте в настольные игры 🎲", "Устройте вечер фильмов 🎥", "Приготовьте что-то вместе 🍕"]
        elif weather == 'хорошая' and company in ['один', 'одна']:
            ideas = ["Сделай фото-прогулку 📸", "Прокатись на велосипеде 🚴‍♀️", "Посети ближайший парк 🚶‍♀️"]
        else:
            ideas = ["Погуляйте с друзьями 🌳", "Поиграйте в футбол ⚽", "Сходите за мороженым 🍦"]

    elif duration == 'на день':
        if weather == 'плохая' and company in ['один', 'одна']:
            ideas = ["Посмотри полный фильм или сериал 🎬", "Прочитай книгу 📚", "Попробуй готовить новый рецепт 🍳"]
        elif weather == 'плохая' and company == 'с друзьями':
            ideas = ["Устройте киновечер 🎥", "Сыграйте в командные игры 🎮", "Готовьте вместе 🍕"]
        elif weather == 'хорошая' and company in ['один', 'одна']:
            ideas = ["Сходи на экскурсию по городу 🏛️", "Проведи день на природе 🌲", "Посети музеи или выставки 🖼️"]
        else:
            ideas = ["Поиграйте в футбол или баскетбол ⚽🏀", "Сходите на пикник 🌞", "Устройте совместный выезд на природу"]

    elif duration == 'на неделю':
        if weather == 'плохая' and company in ['один', 'одна']:
            ideas = ["Начни изучать новый язык 📚", "Освой новое хобби 🎨", "Просмотри сериалы и фильмы 📺"]
        elif weather == 'плохая' and company == 'с друзьями':
            ideas = ["Устройте марафон настольных игр 🎲", "Сходите вместе на мастер-классы 🎓", "Организуйте домашние вечеринки"]
        elif weather == 'хорошая' and company in ['один', 'одна']:
            ideas = ["Планируй походы или путешествия 🚶‍♂️", "Участвуй в спортивных мероприятиях 🏃‍♀️", "Изучи фотографию на улице 📸"]
        else:
            ideas = ["Совместные путешествия с друзьями 🚗", "Спортивные лагеря или тренировки 🏀", "Походы и кемпинг 🏕️"]

    else:
        ideas = ["Попробуй что-то новое!"]

    idea = random.choice(ideas)
    bot.send_message(message.chat.id, f"Вот идея для тебя: {idea}")

bot.infinity_polling()

