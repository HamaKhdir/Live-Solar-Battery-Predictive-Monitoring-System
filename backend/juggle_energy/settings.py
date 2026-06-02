import os
from pathlib import Path
from dotenv import load_dotenv

# ١. پێناسکردنی BASE_DIR لە سەرەتادا
BASE_DIR = Path(__file__).resolve().parent.parent

# ٢. بارکردنی فایلی .env بە ڕێڕەوی ڕەها بۆ کارکردنی بێ کێشە لە هەموو ژینگەیەکدا
load_dotenv(os.path.join(BASE_DIR, '.env'))


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# ٣. ڕاکێشانی کلیلەکان بە داینامیکی لە فایلی .env
SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'daphne',  # دەبێت لێرە بێت (یەکەم دانە بۆ پشتگیری ASGI)
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'corsheaders',
    
    'dashboard',
    'channels',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',

    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # بۆ بەڕێوەبردنی خاوێنی فایلە ستاستیکەکان
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'juggle_energy.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'juggle_energy.wsgi.application'


# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# ڕێکخستنی WhiteNoise بۆ فۆڕمات و کۆمپرێسکردنی فایلەکان
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

CORS_ALLOW_ALL_ORIGINS = True  # تەنها بۆ قۆناغی گەشەپێدان (Development)


# ----------------------------------------------------
# 🔋 ڕێکخستنەکانی ASGI و Channel Layers بۆ ڕێدیس (Redis)
# ----------------------------------------------------
ASGI_APPLICATION = 'juggle_energy.asgi.application'

CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            # لێرەدا بە داینامیکی دەیخوێنێتەوە، ئەگەر نەبوو خۆی لۆکاڵ هۆست بەکاردێنێت
            "hosts": [(os.getenv('REDIS_HOST', '127.0.0.1'), int(os.getenv('REDIS_PORT', 6379)))],
        },
    },
}


# ----------------------------------------------------
# 📡 ڕێکخستنەکانی پرۆتۆکۆلی MQTT (بۆ خوێندنەوەی داتای پاترییەکان)
# ----------------------------------------------------
MQTT_BROKER = os.getenv('MQTT_BROKER', 'localhost')
MQTT_PORT = int(os.getenv('MQTT_PORT', 1883))
MQTT_USER = os.getenv('MQTT_USER', 'None')
MQTT_PASS = os.getenv('MQTT_PASS', 'None')
MQTT_TOPIC = os.getenv('MQTT_TOPIC', 'batteries/+/telemetry')

# گۆڕینی دەقی 'None' بۆ بەهای ڕاستەقینەی پایتۆن ئەگەر یووزەر مۆڵەتی نەوێ
if MQTT_USER == 'None': MQTT_USER = None
if MQTT_PASS == 'None': MQTT_PASS = None