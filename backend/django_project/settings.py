import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = '1i3lg!r2p7rs&f(w@i$db0-&rbx6(0a3bsb=6v0ky^9+#37e)1'
DEBUG = True

ALLOWED_HOSTS = [
    'localhost', 
    '127.0.0.1', 
    '0.0.0.0',
    'yourdomain.com',      # ADD YOUR DOMAIN
    'www.yourdomain.com',  # ADD WITH WWW
    'your-server-ip',      # ADD SERVER IP IF APPLICABLE
]


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'code_generator',  # Only this app needed
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'django_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# NO DATABASE - Using in-memory storage
DATABASES = {}

# Remove authentication requirements
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',  # Allow all requests
    ],
}

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",          # Keep for development
    "http://127.0.0.1:3000",         # Keep for development
    "https://yourdomain.com",        # ADD YOUR ACTUAL DOMAIN
    "https://www.yourdomain.com",    # ADD WITH WWW TOO
]


CORS_ALLOW_CREDENTIALS = True

STATIC_URL = '/static/'
