# Конфигурация (пути к БД, настройки)

import os

# Корень проекта (абсолютный путь)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
# Путь к SQLite-базе данных
DATABASE_PATH = os.path.join(BASE_DIR, 'data', 'exchange.db')

# Общие настройки
DEBUG = True
LOG_LEVEL = "INFO"

# Настройки сервера (если нужно расширение)
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8000