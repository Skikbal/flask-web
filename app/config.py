import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DEBUG = os.getenv("FLASK_ENV") == "development"
    API_URL = os.getenv("API_URL", "http://localhost:5000")
