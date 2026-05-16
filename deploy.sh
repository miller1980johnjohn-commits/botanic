#!/bin/bash

# Botanic - Telegram Bot VPS Deployment Script
# Автоматическое развертывание бота на Ubuntu/Debian

set -e

echo "🚀 Начинаю развертывание Botanic..."

# Проверка прав администратора
if [ "$EUID" -ne 0 ]; then
   echo "❌ Ошибка: Скрипт должен быть запущен с правами sudo"
   exit 1
fi

# Обновление системы
echo "📦 Обновляю систему..."
apt update
apt upgrade -y

# Установка зависимостей
echo "📥 Устанавливаю зависимости..."
apt install -y python3 python3-pip python3-venv git curl

# Создание директории приложения
echo "📁 Создаю директорию приложения..."
mkdir -p /opt/botanic
cd /opt/botanic

# Клонирование репозитория
echo "📥 Клонирую репозиторий..."
if [ -d ".git" ]; then
    git pull origin main
else
    git clone https://github.com/miller1980johnjohn-commits/botanic.git .
fi

# Создание виртуального окружения
echo "🐍 Создаю виртуальное окружение Python..."
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей Python
echo "📚 Устанавливаю Python пакеты..."
pip install --upgrade pip
pip install -r requirements.txt

# Копирование .env файла
echo "⚙️ Создаю .env файл..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "⚠️ ВАЖНО: Отредактируйте /opt/botanic/.env и добавьте ваш TELEGRAM_BOT_TOKEN"
    echo "nano /opt/botanic/.env"
fi

# Установка systemd сервиса
echo "🔧 Устанавливаю systemd сервис..."
cp botanic.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable botanic

# Установка прав
echo "🔐 Устанавливаю права доступа..."
chown -R root:root /opt/botanic
chmod +x /opt/botanic/main.py
chmod +x /opt/botanic/deploy.sh

echo ""
echo "✅ Развертывание завершено!"
echo ""
echo "📝 Следующие шаги:"
echo "1. Отредактируйте .env файл с вашим Telegram токеном:"
echo "   nano /opt/botanic/.env"
echo ""
echo "2. Запустите бота:"
echo "   sudo systemctl start botanic"
echo ""
echo "3. Проверьте статус:"
echo "   sudo systemctl status botanic"
echo ""
echo "4. Просмотрите логи:"
echo "   sudo journalctl -u botanic -f"
echo ""
