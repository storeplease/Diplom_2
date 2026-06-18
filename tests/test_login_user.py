import allure
from methods.user_methods import UserMethods
from data import MESSAGES


class TestLoginUser:

    @allure.title('Логин под существующим пользователем')
    @allure.description('Проверка успешной авторизации пользователя с корректными email и password')
    @allure.feature('Логин пользователя')
    def test_login_existing_user(self, registered_user):
        user_payload, _ = registered_user
        user_methods = UserMethods()
        data, status_code = user_methods.login_user({
            'email': user_payload['email'],
            'password': user_payload['password'],
        })
        assert status_code == 200
        assert data['success'] is True
        assert 'accessToken' in data
        assert 'refreshToken' in data
        assert data['user']['email'] == user_payload['email']

    @allure.title('Логин с неверным логином и паролем')
    @allure.description('Проверка ошибки 401 при авторизации с неверными email или password')
    @allure.feature('Логин пользователя')
    def test_login_wrong_credentials(self):
        user_methods = UserMethods()
        payload = {'email': 'wrong@example.com', 'password': 'wrongpass'}
        data, status_code = user_methods.login_user(payload)
        assert status_code == 401
        assert data['success'] is False
        assert data['message'] == MESSAGES['incorrect_credentials']
