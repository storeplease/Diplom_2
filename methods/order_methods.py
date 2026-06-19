import allure
from methods.base_methods import BaseMethods
from data import BASE_URL, ENDPOINTS, INGREDIENTS


class OrderMethods(BaseMethods):

    def __init__(self):
        self.base_url = BASE_URL

    @staticmethod
    def _resolve_ingredients(ingredient_names):
        if not ingredient_names:
            return []
        return [INGREDIENTS.get(name, name) for name in ingredient_names]

    @allure.step('Создание заказа с ингредиентами: {ingredient_names}')
    def create_order(self, ingredient_names, access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
        ingredients = self._resolve_ingredients(ingredient_names)
        payload = {'ingredients': ingredients}
        return self._post(f'{self.base_url}{ENDPOINTS["orders"]}', json=payload, headers=headers)

    @allure.step('Получение заказов пользователя')
    def get_orders(self, access_token=None):
        headers = {}
        if access_token:
            headers['Authorization'] = access_token
        return self._get(f'{self.base_url}{ENDPOINTS["orders"]}', headers=headers)

