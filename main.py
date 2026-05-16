#!/usr/bin/env python3
"""
Botanic - Telegram Bot для управления растениями
Деплой на VPS через Claude Code
"""

import logging
import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Загрузить переменные окружения
load_dotenv()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Получить токен из .env
TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

if not TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не установлен в .env файле!")

# Обработчики команд
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /start"""
    await update.message.reply_text(
        "🌱 Привет! Я бот **Botanic** для управления вашими растениями.\n\n"
        "Доступные команды:\n"
        "🌿 /help - Справка\n"
        "📊 /status - Статус растений\n"
        "💧 /water - Полить растение\n"
        "ℹ️ /info - О боте",
        parse_mode='Markdown'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /help"""
    help_text = (
        "*🌱 Справка по Botanic*\n\n"
        "*Основные команды:*\n"
        "/start - Начать работу\n"
        "/help - Эта справка\n"
        "/status - Проверить статус растений\n"
        "/water - Полить выбранное растение\n"
        "/info - Информация о боте\n\n"
        "*Как пользоваться:*\n"
        "1. Добавьте информацию о своих растениях\n"
        "2. Проверяйте статус влажности\n"
        "3. Получайте уведомления о поливе\n\n"
        "Вопросы? Свяжитесь с разработчиком!"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /status"""
    status_text = (
        "*📊 Статус растений*\n\n"
        "🌿 Монстера: 75% влаги ✅\n"
        "🌸 Фикус: 45% влаги ⚠️ (нужен полив)\n"
        "🌺 Орхидея: 60% влаги ✅\n"
        "🍀 Суккулент: 30% влаги ✅"
    )
    await update.message.reply_text(status_text, parse_mode='Markdown')

async def water(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /water"""
    await update.message.reply_text(
        "💧 Выберите растение для полива:\n\n"
        "1️⃣ Монстера\n"
        "2️⃣ Фикус\n"
        "3️⃣ Орхидея\n"
        "4️⃣ Суккулент"
    )

async def info(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Команда /info"""
    info_text = (
        "*ℹ️ О боте Botanic*\n\n"
        "*Версия:* 1.0.0\n"
        "*Разработано:* 2026\n"
        "*Платформа:* Telegram\n\n"
        "*Функции:*\n"
        "✅ Мониторинг влажности\n"
        "✅ Уведомления о поливе\n"
        "✅ Управление растениями\n"
        "✅ Статистика\n\n"
        "*Технология:* python-telegram-bot\n"
        "*Развернут на:* VPS (Ubuntu/Debian)"
    )
    await update.message.reply_text(info_text, parse_mode='Markdown')

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(msg="Exception while handling an update:", exc_info=context.error)

def main() -> None:
    """Запуск бота"""
    logger.info("🤖 Запуск бота Botanic...")
    
    # Создать приложение
    application = Application.builder().token(TOKEN).build()
    
    # Добавить обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status))
    application.add_handler(CommandHandler("water", water))
    application.add_handler(CommandHandler("info", info))
    
    # Обработчик ошибок
    application.add_error_handler(error_handler)
    
    logger.info("✅ Бот готов к работе!")
    
    # Запустить бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
