import telebot
import passvorfM1Y1
import smayl
bot = telebot.TeleBot("8320495919:AAHxcOZhqebJqcSt3AiaF6u9s-kVnBkhupw")

@bot.message_handler(commands=['parol'])
def send_passvord(message):
    bot.send_message(message.chat.id, passvorfM1Y1.gen_pass(10))

@bot.message_handler(commands=['smayl'])
def send_smayl(message):
    bot.send_message(message.chat.id, smayl.gen_pass(1))

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.polling()