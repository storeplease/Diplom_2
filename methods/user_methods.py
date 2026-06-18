import allure
import requests
from data import BASE_URL, ENDPOINTS


class UserMethods:

    def __init__(self):
        self.base_url = BASE_URL

    @staticmethod
    def _parse_response(response):
        try:
            return response.json()
        except requests.exceptions.JSONDecodeError:
            return response.text

    @allure.step('Создание пользователя')
    def create_user(self, payload):
        response = requests.post(f'{self.base_url}{ENDPOINTS["register"]}', json=payload, timeout=10)
        return self._parse_response(response), response.status_code

    @allure.step('Авторизация пользователя')
    def login_user(self, payload):
        response = requests.post(f'{self.base_url}{ENDPOINTS["login"]}', json=payload, timeout=10)
        return self._parse_response(response), response.status_code

    @allure.step('Обновление данных пользователя')
    def update_user(self, payload, access_token):
        headers = {'Authorization': access_token}
        response = requests.patch(f'{self.base_url}{ENDPOINTS["user"]}', json=payload, headers=headers, timeout=10)
        return self._parse_response(response), response.status_code

    @allure.step('Удаление пользователя')
    def delete_user(self, access_token):
        headers = {'Authorization': access_token}
        response = requests.delete(f'{self.base_url}{ENDPOINTS["user"]}', headers=headers, timeout=10)
        return self._parse_response(response), response.status_code
