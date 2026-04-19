
import telebot
import requests as re
import time

bot = telebot.TeleBot("TOKEN", parse_mode=None)


#lmstudio url
LLM_BASE_URL = "http://192.168.99.108:1234/api/v1"
lmToken = "LMSTUDIO_TOKEN"


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    response = re.post(
        f"{LLM_BASE_URL}/chat",
        headers={
            "Authorization": f"Bearer {lmToken}",
            "Content-Type": "application/json"
        },
        json={
            "model": "gemma4", # Can use any model, load it from lmstudio
            "input": message.text+"without a markdown language",
            "context_length": 8000,
            "temperature": 0
        }
    )

    if response.status_code == 200:
        data = response.json()
        reply_text = data["output"][0]["content"]
        bot.reply_to(message, reply_text)
    else:
        print(f"Error: {response.status_code} - {response.text}")
        bot.reply_to(message, "Sorry, something went wrong.")



# WIP
@bot.message_handler(commands=['img'])
def send_image(message):
    # Replace with your test image path
    with open("a.jpg", "rb") as img:
        bot.send_photo(message.chat.id, img, caption="Here’s your image!")


while True:
    try:
        bot.infinity_polling(none_stop=True, timeout=60, long_polling_timeout=60)
    except Exception as e:
        print(f"Polling failed: {e}")
        time.sleep(5)  # wait before retrying



