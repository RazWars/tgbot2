import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message

TOKEN = "8210584001:AAF4DECXKljI9Wz1QAgpu6YJWxppzst5_pE"
CHANNEL_ID = -1003906497582  # твой канал

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message()
async def forward_message(message: Message):
    if message.text:
        await bot.send_message(
            chat_id=CHANNEL_ID,
            text=message.text
        )
    elif message.photo:
        await bot.send_photo(
            chat_id=CHANNEL_ID,
            photo=message.photo[-1].file_id,
            caption=message.caption if message.caption else ""
        )
    elif message.video:
        await bot.send_video(
            chat_id=CHANNEL_ID,
            video=message.video.file_id,
            caption=message.caption if message.caption else ""
        )
    elif message.document:
        await bot.send_document(
            chat_id=CHANNEL_ID,
            document=message.document.file_id,
            caption=message.caption if message.caption else ""
        )
    elif message.audio:
        await bot.send_audio(
            chat_id=CHANNEL_ID,
            audio=message.audio.file_id,
            caption=message.caption if message.caption else ""
        )
    elif message.voice:
        await bot.send_voice(
            chat_id=CHANNEL_ID,
            voice=message.voice.file_id
        )
    elif message.video_note:
        await bot.send_video_note(
            chat_id=CHANNEL_ID,
            video_note=message.video_note.file_id
        )
    elif message.sticker:
        await bot.send_sticker(
            chat_id=CHANNEL_ID,
            sticker=message.sticker.file_id
        )
    else:
        await bot.forward_message(
            chat_id=CHANNEL_ID,
            from_chat_id=message.chat.id,
            message_id=message.message_id
        )

async def main():
    print("Бот запущен 🚀")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())