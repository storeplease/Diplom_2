import allure
from methods.order_methods import OrderMethods
from data import MESSAGES


class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией и ингредиентами')
    @allure.description('Проверка успешного создания заказа авторизованным пользователем с валидными ингредиентами')
    @allure.feature('Создание заказа')
    def test_create_order_with_auth_and_ingredients(self, registered_user):
        _, access_token = registered_user
        order_methods = OrderMethods()
        data, status_code = order_methods.create_order(
            ['bun', 'meat'],
            access_token
        )
        assert status_code == 200
        assert data['success'] is True
        assert 'number' in data['order']

    @allure.title('Создание заказа без авторизации')
    @allure.description('Проверка создания заказа без авторизации')
    @allure.feature('Создание заказа')
    def test_create_order_without_auth(self):
        order_methods = OrderMethods()
        data, status_code = order_methods.create_order(['bun'])
        assert status_code == 200
        assert data['success'] is True
        assert 'number' in data['order']

    @allure.title('Создание заказа без ингредиентов')
    @allure.description('Проверка ошибки 400 при создании заказа с пустым списком ингредиентов')
    @allure.feature('Создание заказа')
    def test_create_order_without_ingredients(self, registered_user):
        _, access_token = registered_user
        order_methods = OrderMethods()
        data, status_code = order_methods.create_order([], access_token)
        assert status_code == 400
        assert data['success'] is False
        assert data['message'] == MESSAGES['ingredients_required']

    @allure.title('Создание заказа с неверным хешем ингредиента')
    @allure.description('Проверка ошибки 500 при создании заказа с невалидным хешем ингредиента')
    @allure.feature('Создание заказа')
    def test_create_order_with_invalid_hash(self, registered_user):
        _, access_token = registered_user
        order_methods = OrderMethods()
        response_data, status_code = order_methods.create_order(['invalid'], access_token)
        assert status_code == 500
