
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, FSInputFile, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8495586467:AAHkoH94z4KyPfbVOqiC8zdCjZ-rWiOWCvg"

bot = Bot(TOKEN)
dp = Dispatcher()




@dp.message(F.text == "/start")
async def start(message: Message):
    kb = ReplyKeyboardMarkup(
        keyboard = [
            [KeyboardButton(text="Labbay_Rays"), KeyboardButton(text="Novda")],
            [KeyboardButton(text="IPman")],
            [KeyboardButton(text="Zamonlarosha"), KeyboardButton(text="Kichkina_tabip")],
        ], 
        resize_keyboard = True
    )
    await message.answer("“5-Ta Kinolardan parcha, marhamat tanlang 👇🎬”: ", reply_markup=kb)




@dp.message(F.text == "Labbay_Rays")
async def handle_send_video(message: Message):
    video = FSInputFile("Worl/Hay 1.mp4")
    await message.answer_video(video, caption="“Juda zo‘r kulgili kino ko‘rishni tavsiya beraman 😂🎬🤣👌”")




@dp.message(F.text == "Novda")
async def handle_send_video(message: Message):
    video2 = FSInputFile("Worl/Hay 4.mp4")
    await message.answer_video(video2, caption="🤷‍♂️❓")




@dp.message(F.text == "IPman")
async def handle_send_video(message: Message):
    video2 = FSInputFile("Worl/HAy2.mp4")
    await message.answer_video(video2, caption="IP Man Kung Fu 🥋👊🔥 ")



@dp.message(F.text == "Zamonlarosha")
async def handle_send_video(message: Message):
    video2 = FSInputFile("Worl/HAy3.mp4")
    await message.answer_video(video2, caption="“Jakuuuuuy 🤩🔥✨😎”")




@dp.message(F.text == "Kichkina_tabip")
async def handle_send_video(message: Message):
    video2 = FSInputFile("Worl/Hay bro.mp4")
    await message.answer_video(video2, caption="“Yoshlikka qaytamiz 😄✨🕺💫” ")



async def main():
    print("Bot started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())