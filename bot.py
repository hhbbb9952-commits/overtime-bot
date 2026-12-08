import asyncio
import os
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

# ===== ЗАМЕНИТЕ НА СВОЁ =====
TOKEN = os.getenv("BOT_TOKEN")  # токен задаётся на хостинге
MY_USERNAME = "@Q1185"
CHANNEL_URL = "https://t.me/ooOvertimeee"
# ============================

bot = Bot(TOKEN)
dp = Dispatcher()

keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🛠 Хочу сделать свой мод", callback_data="my_mod")],
    [InlineKeyboardButton(text="📦 Канал с бесплатными модами", url=CHANNEL_URL)],
])


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Выбери, что тебе нужно:", reply_markup=keyboard)


@dp.callback_query(F.data == "my_mod")
async def my_mod(call: CallbackQuery):
    await call.message.answer(f"Чтобы заказать свой мод, напиши мне: {MY_USERNAME}")
    await call.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
