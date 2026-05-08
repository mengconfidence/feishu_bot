import requests
import time
import config

_token_cache = {"token": None, "expire": 0}


def get_tenant_access_token():
    now = time.time()
    if _token_cache["token"] and now < _token_cache["expire"]:
        return _token_cache["token"]

    resp = requests.post(config.FEISHU_TOKEN_URL, json={
        "app_id": config.FEISHU_APP_ID,
        "app_secret": config.FEISHU_APP_SECRET,
    })
    data = resp.json()
    token = data["tenant_access_token"]
    _token_cache["token"] = token
    _token_cache["expire"] = now + data.get("expire", 7200) - 300
    return token


def reply_message(message_id, text):
    token = get_tenant_access_token()
    url = f"{config.FEISHU_MESSAGE_URL}/{message_id}/reply"
    resp = requests.post(url, headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }, json={
        "content": f'{{"text": {repr(text)}}}',
        "msg_type": "text",
    })
    return resp.json()
