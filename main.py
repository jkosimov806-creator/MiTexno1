import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Вставь свой токен от BotFather в кавычки
TOKEN = "ТВОЙ_ТОКЕН_ЗДЕСЬ"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Магазин электроники запущен! Бот работает.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
