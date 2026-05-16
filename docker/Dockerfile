FROM python:3.11-slim

# Установить рабочую директорию
WORKDIR /app

# Установить зависимости системы
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Скопировать requirements.txt
COPY requirements.txt .

# Установить Python зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Скопировать приложение
COPY main.py .
COPY .env .

# Установить права на выполнение
RUN chmod +x main.py

# Запустить приложение
CMD ["python3", "main.py"]
