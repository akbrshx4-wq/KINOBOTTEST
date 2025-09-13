import os
import sqlite3
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# .env fayldan tokenni olish
load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# Database
conn = sqlite3.connect("users.db", check_same_thread=False)
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS users (user_id INTEGER PRIMARY KEY)")
conn.commit()

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    cursor.execute("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (user_id,))
    conn.commit()
    await update.message.reply_text("Salom! 🎬 Raqam yuboring, men kino chiqaraman.")

# Statistikani ko‘rsatish
async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    await update.message.reply_text(f"👥 Botdan foydalanuvchilar soni: {count}")

# Kino chiqarish
async def send_movie(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    if text == "1":
        await update.message.reply_video(
            "BAACAgIAAxkBAAMRaMVdNQojs-2A3cvyZLdOqGEd0rYAArx-AAKaPTFKkFDmp8LhxVI2BA"
        )
    elif text == "2":
        await update.message.reply_video(
            "BAACAgIAAxkBAAMRaMVdNQojs-2A3cvyZLdOqGEd0rYAArx-AAKaPTFKkFDmp8LhxVI2BA"
        )
    else:
        await update.message.reply_text("❌ Bunday raqamli kino topilmadi.")

def main():
    app = Application.builder().token(TOKEN).build()

    # Handlerlarni ro‘yxatdan o‘tkazamiz
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, send_movie))

    app.run_polling()

if __name__ == "__main__":
    main()
