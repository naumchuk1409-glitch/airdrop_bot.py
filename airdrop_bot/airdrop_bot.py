import asyncio
import json
import os
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

TOKEN = "8433686905:AAHUXRPWcppfyE4h5LpwPwEgBUMw_ehLeGU"  # твой токен от BotFather

bot = Bot(token=TOKEN)
dp = Dispatcher()

DATA_FILE = "airdrops.json"

# Загрузка данных
def load_airdrops():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# Сохранение данных
def save_airdrops(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

airdrops = load_airdrops()

@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Привет! Я твой airdrop-помощник 🚀\n\n"
        "Команды:\n"
        "/add Название | Ссылка\n"
        "/list – показать все airdrop"
    )

@dp.message(Command("add"))
async def add_airdrop(message: Message):
    text = message.text.replace("/add", "").strip()
    if "|" not in text:
        await message.answer("Формат: /add Название | Ссылка")
        return

    name, link = text.split("|", 1)
    airdrops.append({
        "name": name.strip(),
        "link": link.strip()
    })

    save_airdrops(airdrops)
    await message.answer(f"Airdrop сохранён:\n{name.strip()}")

@dp.message(Command("list"))
async def list_airdrops(message: Message):
    if not airdrops:
        await message.answer("Список пуст 😢")
        return

    text = "Твои airdrop:\n\n"
    for i, a in enumerate(airdrops, 1):
        text += f"{i}. {a['name']}\n{a['link']}\n\n"

    await message.answer(text)

async def main():
    print("Бот запущен и ждёт сообщений...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
