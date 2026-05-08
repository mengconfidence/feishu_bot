import requests
import config


def chat(user_message, history=None):
    if history is None:
        history = []

    messages = history + [{"role": "user", "content": user_message}]

    resp = requests.post(
        f"{config.MIMO_BASE_URL}/v1/messages",
        headers={
            "x-api-key": config.MIMO_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        },
        json={
            "model": config.MIMO_MODEL,
            "max_tokens": 2048,
            "messages": messages,
        },
        timeout=60,
    )

    if resp.status_code != 200:
        return f"[API Error {resp.status_code}] {resp.text[:200]}"

    data = resp.json()
    return data["content"][0]["text"]
