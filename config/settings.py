from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Налаштування лише для локального запуску (навчальний проєкт)
SECRET_KEY = "dev-only-key-not-for-production"
DEBUG = False  # щоб працювала власна сторінка 404
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

INSTALLED_APPS = ["django.contrib.staticfiles", "main", "company"]
MIDDLEWARE = ["django.middleware.common.CommonMiddleware"]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
}]
LANGUAGE_CODE = "uk"
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
