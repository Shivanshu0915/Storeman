import os
from dotenv import load_dotenv

# Project root is one level above this file (src/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))

# All image assets live here
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

# DB config -> values come from .env file, also given default in case not in env
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "root")
DB_PASS = os.getenv("DB_PASS", "")
DB_NAME = os.getenv("DB_NAME", "project")
ADMIN_USER = os.getenv("ADMIN_USER", "shivanshu")
ADMIN_PASS = os.getenv("ADMIN_PASS", "shivanshu")
def asset(filename):
    """Return full path to an image file inside assets/"""
    return os.path.join(ASSETS_DIR, filename)
