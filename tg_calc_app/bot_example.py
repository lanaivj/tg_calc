"""
Пример Telegram бота с Mini App калькулятором.
Замени WEBAPP_URL на ссылку на твой index.html (с GitHub Pages, Netlify и т.д.)
"""

import os
import logging
from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, ContextTypes

# Токен бота от @BotFather
TELEGRAM_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8414893187:AAEetXuDe8jQa2d_-B_crYPcTL8iCkdCd-A")

# URL твоего Mini App — ссылка на СТРАНИЦУ, не на репозиторий!
# Если index.html на GitHub Pages в репо tg_calc, то так:
WEBAPP_URL = "https://lanaivj.github.io/tg_calc/"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start — показывает кнопку для открытия калькулятора."""
    keyboard = [
        [KeyboardButton("🧮 Открыть калькулятор", web_app=WebAppInfo(url=WEBAPP_URL))]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        "Привет! Нажми кнопку ниже, чтобы открыть калькулятор 👇\n\n"
        "Калькулятор поддерживает:\n"
        "• Базовые операции: +, -, ×, ÷\n"
        "• Научные функции: sin, cos, tan, ln, log, √\n"
        "• Константы: π (pi), e\n"
        "• Степени: x², ^",
        reply_markup=reply_markup
    )


def main() -> None:
    """Запуск бота."""
    if not TELEGRAM_TOKEN or TELEGRAM_TOKEN.startswith("СЮДА"):
        print("❌ Ошибка: не задан TELEGRAM_BOT_TOKEN")
        print("Получи токен у @BotFather в Telegram и укажи в коде или переменной окружения.")
        return

    if "твой-username" in WEBAPP_URL or WEBAPP_URL.endswith(".git"):
        print("❌ Ошибка: WEBAPP_URL должен быть ссылкой на страницу (например https://username.github.io/tg_calc/), не на репозиторий .git")
        print("Загрузи index.html на хостинг (GitHub Pages, Netlify и т.д.) и укажи ссылку в bot_example.py")
        return

    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    logger.info("Бот запущен. Используй /start для открытия калькулятора.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
