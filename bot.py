import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to NEXORA Mining! 🚀\n\n"
        "Your journey starts here.\n"
        "Use /help to see what you can do."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "NEXORA Commands:\n\n"
        "/start - Open NEXORA\n"
        "/mine - Start mining\n"
        "/balance - Check your points\n"
        "/daily - Collect daily rewards\n"
        "/tasks - View tasks\n"
        "/refer - Invite friends\n"
        "/leaderboard - View top miners\n"
        "/wallet - Wallet information"
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing. Add it as a secret.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("NEXORA bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
