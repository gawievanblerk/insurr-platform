"""
Development settings for Insurr Platform project.
"""
from .base import *

DEBUG = True

# Database for development
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Development specific settings
INTERNAL_IPS = [
    '127.0.0.1',
    'localhost',
]