from flask import Flask, request
import requests
import os

# Вставь сюда токен, который прислал @BotFather
TOKEN = "ВСТАВЬ_СЮДА_СВОЙ_ТОКЕН"

# Ссылка на твоё веб-приложение (GitHub Pages)
WEBAPP_URL = "https://mrigorsvehc-design.github.io/Rip7-Random/"

API_URL = f"https://api.telegram.org/bot{TOKEN}"
app = Flask(__name__)


@app.route("/", methods=["GET"])
def index():
    # просто чтобы Render видел, что сервис живой
    return "RIP7 bot is running"


@app.route(f"/webhook/{TOKEN}", methods=["POST"])
def webhook():
    update = request.get_json(silent=True) or {}
    message = update.get("message")
    if message:
        chat_id = message["chat"]["id"]
        text = message.get("text", "")
        if text in ("/start", "/menu"):
            send_welcome(chat_id)
        else:
            send_welcome(chat_id)
    return "ok"


def send_welcome(chat_id):
    payload = {
        "chat_id": chat_id,
        "text": (
            "🎲 <b>RIP7 RANDOM</b>\n\n"
            "Твой персональный генератор удачи и случая:\n"
            "монета, колесо фортуны, кости, карты, магический шар, "
            "автомат, дартс, баскетбол и ещё больше режимов внутри.\n\n"
            "Нажми кнопку ниже, чтобы открыть 👇"
        ),
        "parse_mode": "HTML",
        "reply_markup": {
            "inline_keyboard": [[
                {"text": "🎰 Открыть RIP7 RANDOM", "web_app": {"url": WEBAPP_URL}}
            ]]
        },
    }
    requests.post(f"{API_URL}/sendMessage", json=payload, timeout=10)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
