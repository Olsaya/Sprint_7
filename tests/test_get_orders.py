import pytest
import allure
from methods.order_methods import OrderMethods

@allure.feature('Список заказов')
class TestGetOrders:

    @allure.title('Проверка получения списка всех заказов')
    def test_get_order_list_success(self):
        with allure.step('Отправка GET-запроса для получения списка заказов'):
            response = OrderMethods.get_orders()

        with allure.step('Проверка статус-кода 200'):
            assert response.status_code == 200

        with allure.step('Наличие orders в ответе и вид списка'):
            assert 'orders' in response.json()
            assert isinstance(response.json()['orders'], list)
