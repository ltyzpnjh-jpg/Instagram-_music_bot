import os
import requests
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "🎵 به ربات آهنگ‌یاب خوش آمدید!\n"
        "نام آهنگ یا خواننده را ارسال کنید."
    )

@bot.message_handler(func=lambda message: True)
def search_music(message):
    query = message.text

    url = "https://itunes.apple.com/search"

    params = {
        "term": query,
        "media": "music",
        "limit": 5
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        data = response.json()

        if data["resultCount"] == 0:
            bot.reply_to(message, "آهنگی پیدا نشد 😔")
            return

        for song in data["results"]:
            name = song.get("trackName", "نامشخص")
            artist = song.get("artistName", "نامشخص")
            link = song.get("trackViewUrl", "")

            bot.send_message(
                message.chat.id,
                f"🎵 {name}\n"
                f"🎤 {artist}\n"
                f"🔗 {link}"
            )

    except Exception:
        bot.reply_to(message, "خطا در جست‌وجوی آهنگ!")

bot.infinity_polling()
