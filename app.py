import json
import threading
from flask import Flask, request, jsonify
import config
import feishu
import mimo

app = Flask(__name__)

# Per-user conversation history (in-memory, resets on restart)
chat_histories = {}
MAX_HISTORY = 20


def process_and_reply(message_id, user_id, text):
    try:
        history = chat_histories.get(user_id, [])
        reply = mimo.chat(text, history)
        chat_histories[user_id] = (history + [
            {"role": "user", "content": text},
            {"role": "assistant", "content": reply},
        ])[-MAX_HISTORY:]
        feishu.reply_message(message_id, reply)
    except Exception as e:
        feishu.reply_message(message_id, f"Error: {e}")


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    # URL verification
    if data.get("type") == "url_verification":
        return jsonify({"challenge": data.get("challenge", "")})

    # Message event
    header = data.get("header", {})
    event = data.get("event", {})
    event_type = header.get("event_type", "")

    if event_type == "im.message.receive_v1":
        msg = event.get("message", {})
        msg_type = msg.get("message_type", "")
        message_id = msg.get("message_id", "")

        if msg_type != "text":
            feishu.reply_message(message_id, "Sorry, only text messages are supported.")
            return jsonify({"code": 0})

        content = json.loads(msg.get("content", "{}"))
        text = content.get("text", "").strip()
        if not text:
            return jsonify({"code": 0})

        # Remove @bot mention prefix
        if text.startswith("@"):
            text = text.split(" ", 1)[-1].strip() if " " in text else ""

        if not text:
            return jsonify({"code": 0})

        sender_id = event.get("sender", {}).get("sender_id", {}).get("open_id", "unknown")

        # Process async to avoid Feishu timeout
        threading.Thread(target=process_and_reply, args=(message_id, sender_id, text)).start()

    return jsonify({"code": 0})


@app.route("/", methods=["GET"])
def health():
    return "Feishu Bot is running"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
