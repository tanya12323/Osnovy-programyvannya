import os

from dotenv import load_dotenv
from telebot import TeleBot


def main():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")

    if not token:
        print("Додайте токен бота у файл .env")
        return

    bot = TeleBot(token)

    @bot.message_handler(content_types=[
        "text", "photo", "sticker", "voice", "video",
        "audio", "document", "animation", "video_note"
    ])
    def echo(message):
        chat_id = message.chat.id
        bot.copy_message(chat_id, chat_id, message.message_id)

    bot.infinity_polling()


if __name__ == "__main__":
    main()
