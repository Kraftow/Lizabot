# file: bot.py
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv('BOT_TOKEN')   # токен бота

# ----------------------------------------------------------------------
# Было:
# admin_own = [123456789, 987654321]   # список разрешённых ID
#
# async def restricted(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     if update.effective_user.id not in admin_own:
#         return await update.message.reply_text("Недоступно")
#     # … остальная логика …
# ----------------------------------------------------------------------
# Убрано: теперь команда доступна всем пользователям

async def restricted(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда, которая раньше была ограничена, теперь открыта для всех."""
    # Оставляем прежнюю бизнес‑логику без проверки прав
    await update.message.reply_text("Эта команда теперь доступна каждому!")

# ----------------------------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Привет, {update.effective_user.first_name}! Я готов к работе."
    )
# ----------------------------------------------------------------------

def main() -> None:
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("restricted", restricted))   # прежнее название команды
    print("🤖 Бот запущен")
    app.run_polling()

if __name__ == "__main__":
    main()
