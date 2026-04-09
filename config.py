"""PixelShop Configuration Module"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'pixelshop-secret-key-change-in-production')

    # Database: Use DATABASE_URL env var if set, else SQLite in /tmp (Vercel) or local
    _db_url = os.environ.get('DATABASE_URL')
    if not _db_url:
        # /tmp is the only writable dir on Vercel serverless
        _db_path = '/tmp/pixelshop.db' if os.path.exists('/tmp') else 'pixelshop.db'
        _db_url = f'sqlite:///{_db_path}'
    SQLALCHEMY_DATABASE_URI = _db_url
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
    
    # App settings
    APP_NAME = 'PixelShop'
    ITEMS_PER_PAGE = 12
    
    # Upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload


class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
