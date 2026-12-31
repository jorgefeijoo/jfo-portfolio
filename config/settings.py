"""Configuración del portfolio.

Lo que cambia entre tu ordenador y el servidor (claves, base de datos...) no
está aquí: se lee del archivo .env, que no se sube a Git.
"""

from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent

env = environ.Env()
env.read_env(BASE_DIR / '.env')

DEBUG = env.bool('DEBUG', default=False)
SECRET_KEY = env('SECRET_KEY', default='solo-para-desarrollo' if DEBUG else environ.Env.NOTSET)
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=[])
CSRF_TRUSTED_ORIGINS = env.list('CSRF_TRUSTED_ORIGINS', default=[])

# No están ni «admin» ni «auth»: la web no tiene panel ni usuarios.
INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'web',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

if not DEBUG:
    # En el servidor, WhiteNoise sirve los archivos estáticos (en tu ordenador lo hace runserver).
    MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

ROOT_URLCONF = 'config.urls'
WSGI_APPLICATION = 'config.wsgi.application'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'web.contexto.sitio',
            ],
        },
    },
]

# Base de datos. Solo guarda los mensajes del formulario: los proyectos están en
# contenido/proyectos.py. Con DB_HOST usa MySQL; sin él, un archivo SQLite.
if env('DB_HOST', default=''):
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'HOST': env('DB_HOST'),
            'PORT': env('DB_PORT', default='3306'),
            'NAME': env('DB_NAME'),
            'USER': env('DB_USER'),
            'PASSWORD': env('DB_PASSWORD'),
            'OPTIONS': {'charset': 'utf8mb4'},
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'mensajes.sqlite3',
        }
    }

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Idiomas: español en «/» e inglés en «/en/».
LANGUAGE_CODE = 'es'
LANGUAGES = [('es', 'Español'), ('en', 'English')]
LOCALE_PATHS = [BASE_DIR / 'locale']
USE_I18N = True
TIME_ZONE = 'Europe/Madrid'
USE_TZ = True

# Archivos estáticos: los del diseño (web/static) y los tuyos (contenido/).
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'estaticos'
STATICFILES_DIRS = [
    ('proyectos', BASE_DIR / 'contenido' / 'imagenes'),
    ('logos', BASE_DIR / 'contenido' / 'logos'),
    ('documentos', BASE_DIR / 'contenido' / 'documentos'),
]
STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {
        'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'
        if DEBUG
        else 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

# Seguridad en el servidor, donde DEBUG es False y la web va por HTTPS.
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = env.bool('SECURE_SSL_REDIRECT', default=True)
    SECURE_HSTS_SECONDS = env.int('SECURE_HSTS_SECONDS', default=60 * 60 * 24 * 30)
    CSRF_COOKIE_SECURE = SECURE_SSL_REDIRECT
