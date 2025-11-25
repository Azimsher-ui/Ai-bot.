from google import genai
import telebot
import asyncio
from telebot.async_telebot import AsyncTeleBot
from telebot import TeleBot

AI_API_KEY="AIzaSyCoQ26OZI0OaDSB9PWszk0sRfmhrdFT3wI"
BOT_TOKEN="8375049997:AAHd8vq0JwB6QB3uHdSDYfy6cjAc5TxIZV4"

client = genai.Client(api_key=AI_API_KEY)
bot = AsyncTeleBot("8375049997:AAHd8vq0JwB6QB3uHdSDYfy6cjAc5TxIZV4")

@bot.message_handler(commands=['start'])
async def start_message(message):
    await bot.reply_to(message, "salom, Aniphexning AI botiga xush kelibsiz!")

@bot.message_handler(func=lambda message: True)
async def echo_all(message):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=message.text
        )

        if response.text:
            text = response.text.strip()
        else:
            text = "Javob topilmadi."

        await bot.reply_to(message, text)

    except Exception as e:
        await bot.reply_to(message, f"xatolik yuz berdi: {e}")

print("Dastur ishga tushdi")
asyncio.run(bot.polling())






# #!/usr/bin/python

# # This is a simple echo bot using the decorator mechanism.
# # It echoes any incoming text messages.
# import asyncio
# from telebot.async_telebot import AsyncTeleBot

# bot = AsyncTeleBot('TOKEN')

# # Handle '/start' and '/help'
# @bot.message_handler(commands=['help', 'start'])
# async def send_welcome(message):
#     text = 'Hi, I am EchoBot.\nJust write me something and I will repeat it!'
#     await bot.reply_to(message, text)


# # Handle all other messages with content_type 'text' (content_types defaults to ['text'])
# @bot.message_handler(func=lambda message: True)
# async def echo_message(message):
#     await bot.reply_to(message, message.text)


# asyncio.run(bot.polling())
