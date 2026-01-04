from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8283519183:AAFl7PuAEinvJPR9uOc8zeRl__iTexDPsmQ"

async def cevap(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("TNvZCPpQwkib8ALPbMR3ZZjSS8WCVU1Adk")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("gunceladres", cevap))

print("Bot çalışıyor...")
app.run_polling()
