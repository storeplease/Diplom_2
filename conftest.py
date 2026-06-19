import pytest
from methods.user_methods import UserMethods
from helpers import Helpers


@pytest.fixture
def user_payload():
    unique = Helpers.generate_random_string()
    return {
        'email': f'{unique}@example.com',
        'password': 'password123',
        'name': f'User{unique}',
    }


@pytest.fixture
def user_methods():
    return UserMethods()


@pytest.fixture
def registered_user(user_methods, user_payload):
    _, status_code = user_methods.create_user(user_payload)
    if status_code == 200:
        data, _ = user_methods.login_user({
            'email': user_payload['email'],
            'password': user_payload['password'],
        })
        access_token = data.get('accessToken')
    else:
        access_token = None
    yield user_payload, access_token
    if access_token:
        user_methods.delete_user(access_token)
