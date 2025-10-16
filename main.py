import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command

TOKEN = "8209521153:AAH-xMXaVWBJmKEsfdvgfBFJUyhDo9EsXls"

# ساختن بات و دیسپچر
bot = Bot(token=TOKEN)
dp = Dispatcher()

# 🧙 فرمان start
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer(
        "👋 به دنیای Eldoria خوش اومدی!\nیه ماجراجو تازه از راه رسیده 😎\n\nبرای شروع بنویس: /adventure"
    )

# ⚔️ فرمان adventure
@dp.message(Command("adventure"))
async def cmd_adventure(message: types.Message):
    keyboard = [
        [types.KeyboardButton(text="⚔️ حمله"), types.KeyboardButton(text="🏃 فرار")]
    ]
    markup = types.ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)
    await message.answer(
        "🌲 وارد جنگل شدی و با یه گابلین روبه‌رو شدی!\nمی‌خوای چیکار کنی؟",
        reply_markup=markup
    )

# 🎮 واکنش به انتخاب کاربر
@dp.message(F.text == "⚔️ حمله")
async def attack(message: types.Message):
    await message.answer("💥 به گابلین حمله کردی و شکستش دادی!\n+20 XP 🎖️")

@dp.message(F.text == "🏃 فرار")
async def run_away(message: types.Message):
    await message.answer("🏃 فرار کردی، ولی شاید بعداً شجاع‌تر بشی!")

# 🧩 پیام پیش‌فرض برای هرچیز دیگه
@dp.message()
async def unknown(message: types.Message):
    await message.answer("برای شروع بازی بنویس: /start")

# 🚀 اجرای اصلی
async def main():
    print("🤖 Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
