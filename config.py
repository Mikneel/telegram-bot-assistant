import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_BOT_TOKEN_HERE")

# Telegram ID администраторов (через запятую в .env)
ADMIN_IDS_RAW = os.getenv("ADMIN_IDS", "")
ADMIN_IDS: list[int] = [int(x.strip()) for x in ADMIN_IDS_RAW.split(",") if x.strip()]

# Путь к файлу с базой данных
DB_PATH = os.getenv("DB_PATH", "data/database.json")
