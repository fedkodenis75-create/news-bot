import asyncio
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

BOT_TOKEN = "8705305432:AAHVVCNSsAo7aQPmwsgWjBKloJPswqBWXj8"
ADMINS = [2018532527, 1532985186]

bot = Bot(token="8705305432:AAHVVCNSsAo7aQPmwsgWjBKloJPswqBWXj8")
dp = Dispatcher()

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📢 Надіслати новину")]
    ],
    resize_keyboard=True
)

class NewsState(StatesGroup):
    waiting = State()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("⚡️ Прийом новин", reply_markup=menu)

@dp.message(F.text == "📢 Надіслати новину")
async def ask_news(message: Message, state: FSMContext):
    await state.set_state(NewsState.waiting)
    await message.answer("Надішли новину одним повідомленням")

@dp.message(NewsState.waiting)
async def get_news(message: Message, state: FSMContext):
    user = message.from_user

    text = message.caption or message.text or "📷 Медіа без тексту"
   author = f"{user.full_name}"
if user.username:
    author += f" (@{user.username})"
    time_now = datetime.now().strftime("%H:%M %d.%m")

    await message.answer("✅ Новину отримано!")

    for admin_id in ADMINS:
        await bot.send_message(
            admin_id,
            f"🚨 НОВА НОВИНА\n\n"
            f"👤 Автор: {author}\n"
            f"⏰ Час: {time_now}\n"
            f"📝 {text}"
        )

        if message.photo:
            await bot.send_photo(admin_id, message.photo[-1].file_id)
        elif message.video:
            await bot.send_video(admin_id, message.video.file_id)

    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
