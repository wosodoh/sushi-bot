import os
from dotenv import load_dotenv

# Загружаем переменные из .env файла (если он есть локально)
load_dotenv()

# Конфигурация бота
# Убираем сам токен из кода, оставляем только чтение переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Путь к JSON (лучше использовать относительный путь, а не абсолютный c:\Users...)
GOOGLE_CREDS_PATH = os.getenv("GOOGLE_CREDS_PATH", "credentials.json")

# ID Google таблицы
GOOGLE_SHEET_URL = "https://docs.google.com/spreadsheets/d/1QOilqpwWr-oYwQ_eLqGtI1iplnvHGIssTCKLHe4Dn78/edit?usp=sharing"

SHEET_NAME = os.getenv("SHEET_NAME", "Заказы")