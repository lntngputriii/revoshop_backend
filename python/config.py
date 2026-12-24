import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

DEBUG = os.getenv ("FLASK_DEBUG", "False").lower() == "true"
#jadinya kalo nilai true, debug nya aktif tapi kalo false dia debugnya mati