import pytest
from django.contrib.auth import get_user_model


@pytest.mark.django_db
def test_create_user():
    User = get_user_model()

    user = User.objects.create_user(
        username="testuser",
        password="testpassword",
    )

    assert user.pk is not None
    assert user.username == "testuser"
    assert user.check_password("testpassword")
    assert user.is_active is True
