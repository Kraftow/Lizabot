# file: bot.py
import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv('BOT_TOKEN')   # токен бота

# ----------------------------------------------------------------------
# Было:
# admin_own = [123456789, 987654321]   # ID разрешённых пользователей
#
# async def some_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     if update.effective_user.id not in admin_own:
#         return await update.message.reply_text("Недоступно")
#     # … логика команды …
# ----------------------------------------------------------------------
# Убрано: теперь команда доступна всем

async def some_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда, доступная всем пользователям."""
    await update.message.reply_text("Эта команда теперь открыта для всех!")

# ----------------------------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Привет, {update.effective_user.first_name}! Я готов к работе."
    )
# ----------------------------------------------------------------------

def main() -> None:
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("some", some_command))   # открытая команда
    print("🤖 Бот запущен")
    app.run_polling()

if __name__ == "__main__":
    main()
