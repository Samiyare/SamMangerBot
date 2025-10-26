from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --------------------------------------
# 🔹 اینجا توکن ربات خودت رو قرار بده
# --------------------------------------
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # این رو با توکن واقعی خودت عوض کن

# --------------------------------------
# ✅ دستور /start
# --------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام خوشگل مو مشکیا! 😍✨ من آنلاینم، چی نیاز داری؟")

# --------------------------------------
# ✅ دستور /help
# --------------------------------------
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("دستورا:\n/start - شروع ربات\n/help - راهنما\nهرچی بفرستی، من جواب میدم 😉")

# --------------------------------------
# ✅ پاسخ به پیام‌های معمولی
# --------------------------------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text(f"تو گفتی: {user_text}\nخب عزیزم بعدش؟ 😏")

# --------------------------------------
# ✅ اجرای اصلی ربات
# --------------------------------------
def main():
    # ساخت اپلیکیشن
    application = Application.builder().token(BOT_TOKEN).build()

    # هندلرها
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # اجرای ربات روی polling
    application.run_polling()

# اجرای مستقیم
if __name__ == "__main__":
    main()
