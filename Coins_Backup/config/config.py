import os
from dotenv import load_dotenv

# تحميل متغيرات البيئة من ملف .env
load_dotenv()

# ==================================================
# Weather API Configuration
# ==================================================

API_KEY = os.getenv("API_TOKEN")
CITY_NAME = "Sanaa"

# ==================================================
# Kafka Configuration
# ==================================================

KAFKA_BROKERS = (
    "192.168.8.156",
    "192.168.8.156",
    "192.168.8.156",
)

KAFKA_TOPIC = "weather_topic"

# ==================================================
# PostgreSQL Configuration
# ==================================================

POSTGRES_CONFIG = {
    "host": "localhost",
    "port": 6432,
    "dbname": "weatherdb",
    "user": "coin_user",
    "password": "coin_pass",
}