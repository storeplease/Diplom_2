import allure
from methods.base_methods import BaseMethods
from data import BASE_URL, ENDPOINTS


class UserMethods(BaseMethods):

    def __init__(self):
        self.base_url = BASE_URL

    @allure.step('Создание пользователя')
    def create_user(self, payload):
        return self._post(f'{self.base_url}{ENDPOINTS["register"]}', json=payload)

    @allure.step('Авторизация пользователя')
    def login_user(self, payload):
        return self._post(f'{self.base_url}{ENDPOINTS["login"]}', json=payload)

    @allure.step('Обновление данных пользователя')
    def update_user(self, payload, access_token):
        headers = {'Authorization': access_token}
        return self._patch(f'{self.base_url}{ENDPOINTS["user"]}', json=payload, headers=headers)

    @allure.step('Удаление пользователя')
    def delete_user(self, access_token):
        headers = {'Authorization': access_token}
        return self._delete(f'{self.base_url}{ENDPOINTS["user"]}', headers=headers)
    
