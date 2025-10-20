import os
from datetime import timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


SECRET_KEY = 'django-insecure-@x#)3k=3y6p^p7e%afp$ej+c$2cp76)(b25dyzj98yg*9nsfv6'
DEBUG = True # оставляем пока на TRUE потмоу что мы в стадии разработки, у нас пока не происходит деплой 
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']
# массив данных куда мы помещаем хосты и домены 
# от которых наш сайт будет принимать запросы, банально вопросы безопастности 

# ДЕЛАЕМ РАЗДЕЛЕНИЕ INSTALLED APPS
# в DJANGO_APPS чисто базовые приложения DJANGO котоыре идут в фреймворке по умолчанию которые необходимы для его работы
DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
# ПРИЛОЖЕНИЯ КОТОРЫЕ СКАЧАНЫ БЛАГОДОРЯ БИБЛИОТЕКАМ, ну банально те же самые библиотеки
THIRD_PARTY_APPS = [
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
]
# здесь будут регистрироваться непосредственно приложения которые мы создаем
LOCAL_APPS =[
    'apps.users',
    'apps.authentication',
]
# в конце мы собственно создаем наш installed_apps куда собственно мы и добавляем наши 3 разделенные apps
INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS 

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware', # вписываем его сюда для работы нашей библиотеки
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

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

WSGI_APPLICATION = 'config.wsgi.application'


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR.parent.parent / 'databases' / 'user.db',
    }
}
# DJANGO REST Framework ч
REST_FRAMEWORK ={
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',# JWT Аутентификация по токенам
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',# доступ только авторизованным пользователям
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
}
# JWT settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=200),# токент будет существовать 200 минут пользователь может столько времени пользоваться сайтом 
    'REFRESH_TOKEN_LIFETIME': timedelta(days= 7),# эта и нижняя служат для обновления токенов, 7 дней 
    'ROTATE_REFRESH_TOKENS': True,
}

AUTH_USER_MODEL = 'users.User'

# CORS settings
CORS_ALLOWED_ORIGINS =[
    "http://localhost:3000",
    "http://127.0.0.1:3000", # источники от которых мы принимаем    запросы для нашей API
    "http://localhost:8000", # и источники это наш фронтенд изза этого мы указываем эти порты 3000 порт это
    "http://127.0.0.1:8000", # если что наш фронтенд на VUE, а 8000 это API на тком обычно работает DKANGO API-GATEWAY
]
# CORS_ALLOWED_ORIGINS = True # только для разработки если на определнных портах не работает фронт или API, но по-хорошему отрубить и не использовать 
CORS_ALLOW_CREDENTIALS = True

# Дополнительные CORS настройки
CORS_ALLOW_HEADERS = [
    'accept',
    'accept-encoding',
    'authorization',
    'content-type',
    'dnt',
    'origin',
    'user-agent',
    'x-csrftoken',
    'x-requested-with',
]

CORS_ALLOW_METHODS = [
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
]

LANGUAGE_CODE = 'en-us' # язык 
TIME_ZONE = 'UTC' # время по миру  
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# логирование которое в случае чего поомжет отслаеживать ошибки 
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
        },
        'apps.users': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}