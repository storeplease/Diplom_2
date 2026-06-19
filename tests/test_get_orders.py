import allure
from methods.order_methods import OrderMethods
from data import MESSAGES


class TestGetOrders:

    @allure.title('Получение заказов авторизованного пользователя')
    @allure.description('Проверка получения списка заказов авторизованным пользователем')
    @allure.feature('Получение заказов')
    def test_get_orders_with_auth(self, registered_user):
        _, access_token = registered_user
        order_methods = OrderMethods()
        order_methods.create_order(['bun'], access_token)
        data, status_code = order_methods.get_orders(access_token)
        assert status_code == 200
        assert data['success'] is True
        assert 'orders' in data
        assert 'total' in data

    @allure.title('Получение заказов без авторизации')
    @allure.description('Проверка ошибки 401 при получении заказов без авторизации')
    @allure.feature('Получение заказов')
    def test_get_orders_without_auth(self):
        order_methods = OrderMethods()
        data, status_code = order_methods.get_orders()
        assert status_code == 401
        assert data['success'] is False
        assert data['message'] == MESSAGES['not_authorised']
