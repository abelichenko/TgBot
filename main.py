import random
import string
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "5111809751:AAEzXGOGuQK97-Y5YjBAh1QNrIv95D7HdJk"

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    password = generate_password()
    await update.message.reply_text(f"Ваш пароль:\n{password}")

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
