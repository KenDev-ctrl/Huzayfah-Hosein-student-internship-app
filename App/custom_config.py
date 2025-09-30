import os

# Custom configuration for Replit environment
SQLALCHEMY_DATABASE_URI = "sqlite:///temp-database.db"
SECRET_KEY = os.environ.get('SECRET_KEY', 'replit-dev-secret-key')

# Replit-specific configurations for development
DEBUG = True
ENV = 'development'

# Disable CSRF for cookies in development (since we're using HTTP in development)
JWT_COOKIE_SECURE = False

# Allow requests from all hosts (required for Replit proxy)
SERVER_NAME = None
APPLICATION_ROOT = '/'
PREFERRED_URL_SCHEME = 'http'