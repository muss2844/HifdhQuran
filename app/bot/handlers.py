import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from app.core.config import settings

bot = Bot(token=settings.telegram_token)
dp = Dispatcher()

async def cmd_start(message: types.Message):
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("حفظ جديد"))
    kb.add(KeyboardButton("متابعة"))
    kb.add(KeyboardButton("/complete <نص>"))
    await message.answer("أهلاً — مرحباً بك في بوت حفظ القرآن\nاضغط لأحد الخيارات:", reply_markup=kb)

@dp.message(commands=["start", "help"])
async def on_start(message: types.Message):
    await cmd_start(message)

@dp.message(commands=["complete"])
async def complete_handler(message: types.Message):
    # format: /complete partial text
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.reply("أرسل نص جزء من الآية بعد الأمر: /complete <نص>")
        return
    partial = parts[1].strip()
    from app.services.quran_service import complete_aya
    res = complete_aya(partial)
    if res:
        await message.reply(f"{res['text']}\n\nسورة {res['surah']} آية {res['ayah']}")
    else:
        await message.reply("لم أجد تكملة مطابقة")

async def start_bot():
    # Start polling (MVP). In production consider webhooks.
    await dp.start_polling(bot)
