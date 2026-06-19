import allure
from methods.user_methods import UserMethods
from data import MESSAGES


class TestUpdateUser:

    @allure.title('Изменение email пользователя с авторизацией')
    @allure.description('Проверка успешного изменения email авторизованным пользователем')
    @allure.feature('Изменение данных пользователя')
    def test_update_user_email_with_auth(self, registered_user):
        user_payload, access_token = registered_user
        user_methods = UserMethods()
        new_email = 'new_' + user_payload['email']
        data, status_code = user_methods.update_user({'email': new_email}, access_token)
        assert status_code == 200
        assert data['success'] is True
        assert data['user']['email'] == new_email

    @allure.title('Изменение name пользователя с авторизацией')
    @allure.description('Проверка успешного изменения имени авторизованным пользователем')
    @allure.feature('Изменение данных пользователя')
    def test_update_user_name_with_auth(self, registered_user):
        user_payload, access_token = registered_user
        user_methods = UserMethods()
        new_name = 'New_' + user_payload['name']
        data, status_code = user_methods.update_user({'name': new_name}, access_token)
        assert status_code == 200
        assert data['success'] is True
        assert data['user']['name'] == new_name

    @allure.title('Изменение данных пользователя без авторизации')
    @allure.description('Проверка ошибки 401 при изменении данных без авторизации')
    @allure.feature('Изменение данных пользователя')
    def test_update_user_without_auth(self):
        user_methods = UserMethods()
        data, status_code = user_methods.update_user({'name': 'NewName'}, None)
        assert status_code == 401
        assert data['success'] is False
        assert data['message'] == MESSAGES['not_authorised']
