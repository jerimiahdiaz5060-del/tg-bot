from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("机器人已经成功运行了 ✅")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("test", test))

app.run_polling()
