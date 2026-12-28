import os
import json
import urllib.request
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.get("/")
async def home():
    return {"message": "NEXORA is online!"}

@app.post("/webhook")
async def webhook(request: Request):
    secret = os.getenv("TELEGRAM_WEBHOOK_SECRET")
    received = request.headers.get("X-Telegram-Bot-Api-Secret-Token")

    if not secret or received != secret:
        raise HTTPException(status_code=403, detail="Unauthorized")

    token = os.getenv("BOT_TOKEN")
    if not token:
        raise HTTPException(status_code=500, detail="Bot token missing")

    data = await request.json()
    message = data.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text", "")

    if not chat_id or not text:
        return {"ok": True}

    if text.startswith("/start"):
        reply = "Welcome to NEXORA Mining! 🚀\n\nYour journey starts here.\nUse /help to see what you can do."
    elif text.startswith("/help"):
        reply = "NEXORA Commands:\n\n/mine - Start mining\n/balance - Check your points\n/daily - Collect daily rewards\n/tasks - View tasks\n/refer - Invite friends\n/leaderboard - View top miners\n/wallet - Wallet information"
    else:
        reply = "Welcome to NEXORA! Use /help to see available commands."

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps({"chat_id": chat_id, "text": reply}).encode()

    req = urllib.request.Request(
        url, data=payload,
        headers={"Content-Type": "application/json"}
    )

    urllib.request.urlopen(req, timeout=10)
    return {"ok": True}
