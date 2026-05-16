# Botanic - Telegram Bot

🤖 Telegram бот для управления растениями и сада, развернутый на VPS через Claude Code.

## 📋 Требования

- Python 3.9+
- pip
- systemd (для Linux VPS)

## 🚀 Быстрая установка на VPS

### Способ 1: Автоматический деплой

```bash
sudo bash deploy.sh
```

### Способ 2: Ручная установка

```bash
# 1. Обновите систему
sudo apt update && sudo apt upgrade -y

# 2. Установите Python и pip
sudo apt install python3 python3-pip -y

# 3. Клонируйте репозиторий
git clone https://github.com/miller1980johnjohn-commits/botanic.git
cd botanic

# 4. Установите зависимости
pip3 install -r requirements.txt

# 5. Скопируйте .env файл
cp .env.example .env

# 6. Отредактируйте .env с вашим токеном
sudo nano .env

# 7. Скопируйте systemd сервис
sudo cp botanic.service /etc/systemd/system/

# 8. Запустите сервис
sudo systemctl daemon-reload
sudo systemctl enable botanic
sudo systemctl start botanic

# 9. Проверьте статус
sudo systemctl status botanic
```

### Способ 3: Docker

```bash
docker-compose up -d
```

## 📝 Получение Telegram токена

1. Откройте Telegram и найдите **@BotFather**
2. Отправьте команду `/newbot`
3. Следуйте инструкциям (введите имя и username бота)
4. Скопируйте полученный токен
5. Вставьте его в файл `.env`:

```env
TELEGRAM_BOT_TOKEN=ваш_токен_здесь
```

## 🎮 Команды бота

- `/start` - Начать работу
- `/help` - Справка
- `/status` - Статус растений
- `/water` - Полить растение
- `/info` - Информация о боте

## 📊 Мониторинг

```bash
# Просмотр логов
sudo journalctl -u botanic -f

# Проверка статуса
sudo systemctl status botanic

# Перезагрузка бота
sudo systemctl restart botanic

# Остановка бота
sudo systemctl stop botanic
```

## 🔧 Структура проекта

```
botanic/
├── main.py                 # Основной файл бота
├── requirements.txt        # Зависимости Python
├── .env.example           # Шаблон переменных
├── .env                   # Переменные окружения (не коммитить!)
├── .gitignore             # Исключение файлов
├── botanic.service        # systemd конфиг
├── deploy.sh              # Скрипт деплоя
├── docker/
│   └── Dockerfile         # Docker образ
└── docker-compose.yml     # Docker Compose
```

## 🛠️ Решение проблем

### Бот не запускается

```bash
# Проверьте логи
sudo journalctl -u botanic -n 50

# Проверьте токен в .env
cat .env

# Проверьте синтаксис Python
python3 main.py
```

### Проблемы с подключением

```bash
# Проверьте интернет
ping 8.8.8.8

# Проверьте firewall
sudo ufw status

# Разрешите ис��одящие соединения
sudo ufw allow out 443
```

## 📚 Дополнительно

- [Документация python-telegram-bot](https://python-telegram-bot.readthedocs.io/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [systemd документация](https://systemd.io/)

## 📄 Лицензия

MIT License - Свободно используйте и модифицируйте!

## 👨‍💻 Автор

Создано для управления растениями через Telegram 🌱
