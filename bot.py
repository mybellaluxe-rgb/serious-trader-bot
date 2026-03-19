import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "8684426205:AAFKXGQ8SyOlbdh_60EgYEpVzaw8L9cavlA")
CHANNEL_LINK = "https://t.me/+N4hjiJXwO-5lNjk9"

WELCOME_MESSAGE = """
👋 *Welcome to The Serious Trader!*

We share *1–2 Forex signals daily* based purely on our own technical analysis.

📊 *What we trade:*
• EUR/USD, GBP/USD & major pairs
• Clear Entry, Stop Loss & TP levels
• Real-time trade updates
• Full result transparency — wins & losses

💳 *Membership:* 354 Stars/month
📲 Cancel anytime inside Telegram

👇 *Tap below to join the VIP channel:*

⚠️ _All signals are based on our own analysis only. No guaranteed results. Trade responsibly._
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⭐ Join VIP Channel — 354 Stars/mo", url=CHANNEL_LINK)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        WELCOME_MESSAGE,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("⭐ Join VIP Channel — 354 Stars/mo", url=CHANNEL_LINK)]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        WELCOME_MESSAGE,
        parse_mode='Markdown',
        reply_markup=reply_markup
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
