from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import json
from config import BOT_TOKEN, SAFE_MODE
from datetime import datetime

with open("texts/ru.json", encoding="utf-8") as f:
    TEXTS = json.load(f)

if SAFE_MODE:
    from storage.fake_dao import upsert_user, add_message
else:
    from storage.dao import upsert_user, add_message

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

@dp.message_handler(commands=["start"])
async def cmd_start(message: types.Message):
    await message.answer(TEXTS.get("start", "Привет!"))

@dp.message_handler(commands=["help"])
async def cmd_help(message: types.Message):
    await message.answer(TEXTS.get("help", "Команды:\n/start\n/help"))

@dp.message_handler()
async def echo(message: types.Message):
    await message.answer(TEXTS.get("unknown", "Я тебя не понял."))
    try:
        upsert_user(message.from_user.id, message.from_user.username)
        add_message(message.from_user.id, message.text, datetime.now())
    except Exception as e:
        print("[LOG] Ошибка при сохранении:", e)

if __name__ == "__main__":
    executor.start_polling(dp)