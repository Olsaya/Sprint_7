import pytest
import allure
from generators import generate_fake_courier
from methods.courier_methods import CourierMethods
from data import Message


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, delete_courier):
        with allure.step('Создание валидных данных для курьера'):
            courier_data = generate_fake_courier()
            login = courier_data['login']
            password = courier_data['password']

        with allure.step('Отправка POST-запроса на создание курьера'):
            response = CourierMethods.create_courier(courier_data)

        with allure.step('Проверяем, что выходит статус-код 201 и возвращает {"ok": true}'):
            assert response.status_code == 201
            assert response.json() == {'ok': True}

        delete_courier.append((login, password))

    @allure.title('Нельзя создать курьера с существующим логином')
    def test_create_courier_with_existing_login_conflict(self, create_and_delete_courier):
        with allure.step('Получение логина и пароля существующего курьера'):
            login, password = create_and_delete_courier

        with allure.step('Повторная отправка запроса на создание курьера с тем же логином'):
            response = CourierMethods.create_courier({'login': login, 'password': password})

        with allure.step('Проверяем, что статус-код 409 и возвращает сообщение об ошибке'):
            assert response.status_code == 409
            assert Message.CREATE_COURIER_ALREADY_EXISTS in response.json().get('message')

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title('Нельзя создать курьера без обязательного поля login или password')
    def test_create_courier_without_required_field_error(self, field):
        with allure.step('Создание валидных данных для курьера и удаление обязательных полей'):
            courier_data = generate_fake_courier()
            del courier_data[field]

        with allure.step('Отправка POST-запроса на создание курьера'):
            response = CourierMethods.create_courier(courier_data)

        with allure.step('Проверяем, что статус-код 400 и возвращает сообщение об ошибке'):
            assert response.status_code == 400
            assert response.json().get('message') == Message.CREATE_COURIER_MISSING_FIELDS
