from .base import *

DEBUG = False

EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
]

DATABASES["default"]["TEST"] = {
    "NAME": "test_finalproject",
}

STORAGES["default"] = {
    "BACKEND": "django.core.files.storage.InMemoryStorage",
}