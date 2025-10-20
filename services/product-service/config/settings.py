import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'product-service-secret-key-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

THIRD_PARTY_APPS = [
    'rest_framework',
    'corsheaders', #для общения APIGATEWAY и frontend
    'django_filters', #для фиьтрации наших товаров 
]

LOCAL_APPS = [
    'apps.products', 
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'apps.products.middleware.JWTAuthenticationMiddleware', #для проверки JWT токенов от других сервисов 
    #чтоб мы точно знали что если это каакой то запрос на создание или удаление товара мы должны убедится
    # в том что это запрос от другого сервиса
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

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR.parent.parent / 'databases' / 'product.db', # ну тут указываем путь к нашей папке с БДшкой 
    }
}

REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20, # тут мы добавили пагинацию 20 карточек товара на 1 страницу 
}

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

# CORS_ALLOW_ALL_ORIGINS = True

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Redis настройки
REDIS_HOST = 'localhost'
REDIS_PORT = 6379
REDIS_DB = 0
# для чего нам вообще REDIS? для правильной обработки ивентов у нас будут ивенты между сервисами, например сделали заказ 
# после заказа нам надо сделать ивент на очистку корзины, приложение ORDERS выставило ивент на редисе а к этому редису подключены все остальные приложения 
# и сервисы, приложение CARD видит ивент в редисе проверяет JWT токен действительно наш сервис все норм все круто, 
# мы делаем ивент снова, отработали  снова в редис послали инфу закрыли его и все ивент закрыт и через редис другому приложению тоже пришла инфа что ивент закрыт
# и все это общение происходит через независимое облако редис, напрямую микросервесы не общаются 
  