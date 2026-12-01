from django.conf import settings


def test_debug_is_disabled():
    assert settings.DEBUG is False


def test_custom_user_model():
    assert settings.AUTH_USER_MODEL == "users.User"
