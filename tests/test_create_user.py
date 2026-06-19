import pytest
import allure
from methods.user_methods import UserMethods
from data import MESSAGES


class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    @allure.description('Проверка успешной регистрации нового пользователя с уникальными email, password и name')
    @allure.feature('Создание пользователя')
    def test_create_unique_user(self, user_payload, user_methods):
        data, status_code = user_methods.create_user(user_payload)
        assert status_code == 200
        assert data['success'] is True
        assert data['user']['email'] == user_payload['email']
        assert data['user']['name'] == user_payload['name']
        assert 'accessToken' in data
        if data.get('accessToken'):
            user_methods.delete_user(data['accessToken'])

    @allure.title('Создание пользователя, который уже зарегистрирован')
    @allure.description('Проверка ошибки 403 при повторной регистрации пользователя с теми же данными')
    @allure.feature('Создание пользователя')
    def test_create_duplicate_user(self, user_payload, user_methods):
        user_methods.create_user(user_payload)
        data, status_code = user_methods.create_user(user_payload)
        assert status_code == 403
        assert data['success'] is False
        assert data['message'] == MESSAGES['user_already_exists']

    @allure.title('Создание пользователя без обязательного поля')
    @allure.description('Проверка ошибки 403 при пропуске одного из обязательных полей: email, password или name')
    @allure.feature('Создание пользователя')
    @pytest.mark.parametrize('field', ['email', 'password', 'name'])
    def test_create_user_without_field(self, field, user_methods):
        payload = {'email': 'test@example.com', 'password': 'pass123', 'name': 'Test'}
        del payload[field]
        data, status_code = user_methods.create_user(payload)
        assert status_code == 403
        assert data['success'] is False
        assert data['message'] == MESSAGES['required_fields']
