import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import google.generativeai as genai

# SIZNING KALITLARINGIZ
TELEGRAM_TOKEN = "8326413513:AAHNM67KSBEkrP641DTodi3FKDmiDesKkkI"
GEMINI_API_KEY = "AIzaSyCxl1kjtYL7OMqfhC3OwN5r4Sz48vkf7eI"

# Gemini AI-ni sozlash
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# Bot va Dispatcher yaratish
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

# Har bir foydalanuvchi uchun chat tarixini saqlash
user_sessions = {}

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    user_sessions[message.from_user.id] = model.start_chat(history=[])
    await message.answer("Salom! Men Gemini AI botman. Savolingizni bering, ChatGPT kabi javob beraman!")

@dp.message()
async def chat_with_ai(message: types.Message):
    user_id = message.from_user.id
    if user_id not in user_sessions:
        user_sessions[user_id] = model.start_chat(history=[])

    try:
        # AI-dan javob olish
        response = user_sessions[user_id].send_message(message.text)
        await message.answer(response.text)
    except Exception as e:
        print(f"Xato: {e}")
        await message.answer("Xatolik yuz berdi. Kalitni tekshiring yoki birozdan so'ng yozing.")

async def main():
    logging.basicConfig(level=logging.INFO)
    print("Bot yoqildi! Telegramda yozib ko'ring...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())