# Configuration file for Personnel Management Application
# Copy this to config.py and update with your settings

import os

# Database Configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'Mohamed@mysql'),
    'database': os.getenv('DB_NAME', 'personnel_db'),
    'port': int(os.getenv('DB_PORT', 3306))
}

# Flask Configuration
SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-this-in-production')
DEBUG = os.getenv('DEBUG', True)
HOST = os.getenv('HOST', 'localhost')
PORT = int(os.getenv('PORT', 5000))

# Application Configuration
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = os.getenv('LOG_FILE', 'app.log')

# Session
PERMANENT_SESSION_LIFETIME = 1800  # 30 minutes

# Pagination
ITEMS_PER_PAGE = 25
