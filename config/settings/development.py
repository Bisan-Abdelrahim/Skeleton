from .base import *

DEBUG = env.bool("DEBUG", default=True)

EMAIL_BACKEND = (
    "django.core.mail.backends.console.EmailBackend"
)