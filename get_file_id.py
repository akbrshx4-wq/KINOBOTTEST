from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Salom 🎬 Menga kino faylini (video) yuboring yoki forward qiling, men sizga file_id beraman.")

# Forward qilingan videodan file_id olish
async def get_file_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.video:  # agar video forward qilingan bo‘lsa
        file_id = update.message.video.file_id
        await update.message.reply_text(f"📂 File ID: {file_id}")
    else:
        await update.message.reply_text("❌ Bu video emas!")

def main():
    app = Application.builder().token("8317310380:AAGHcJj6vr3gbVpgItnX3PvE6c78AlDeSpk").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.VIDEO, get_file_id))  # video kelganda file_id chiqaradi

    app.run_polling()

if __name__ == "__main__":
    main()
