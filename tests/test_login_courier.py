import allure
import requests
from faker import Faker

from test_url import COURIER_LOGIN_URL
from test_data import (
    ERROR_LOGIN_COURIER_200,
    ERROR_LOGIN_COURIER_400,
    ERROR_LOGIN_COURIER_404,
    ERROR_LOGIN_COURIER_ID,
    MESSAGE_NOT_ENOUGH_DATA_LOGIN,
    MESSAGE_COURIER_NOT_FOUND,
    ID_FIELD,
    MESSAGE_FIELD
)
from helper import login_courier, register_new_courier_and_return_login_password, delete_courier

fake = Faker()


class TestLoginCourier:

    @allure.title("Авторизация возвращает 200")
    @allure.description("Проверяем, что курьер может авторизоваться с корректными данными и получить код 200.")
    def test_login_courier_returns_200(self):
        courier_data = register_new_courier_and_return_login_password()
        login, password = courier_data[0], courier_data[1]
        response = login_courier(login, password)

        assert response.status_code == 200, ERROR_LOGIN_COURIER_200.format(status_code=response.status_code)
        assert ID_FIELD in response.json(), ERROR_LOGIN_COURIER_ID
        courier_id = response.json().get(ID_FIELD)
        delete_courier(courier_id)

    @allure.title("Без login возвращает 400")
    @allure.description("Проверяем, что запрос без поля login возвращает код 400.")
    def test_login_courier_without_login_returns_400(self):
        payload = {
            "password": fake.password()
        }
        response = requests.post(COURIER_LOGIN_URL, data=payload)

        assert response.status_code == 400, ERROR_LOGIN_COURIER_400.format(status_code=response.status_code)
        assert MESSAGE_NOT_ENOUGH_DATA_LOGIN in response.json().get(MESSAGE_FIELD, "")

    @allure.title("Без password возвращает 400")
    @allure.description("Проверяем, что запрос без поля password возвращает код 400.")
    def test_login_courier_without_password_returns_400(self):
        payload = {
            "login": fake.user_name()
        }
        response = requests.post(COURIER_LOGIN_URL, data=payload)

        assert response.status_code == 400, ERROR_LOGIN_COURIER_400.format(status_code=response.status_code)
        assert MESSAGE_NOT_ENOUGH_DATA_LOGIN in response.json().get(MESSAGE_FIELD, "")

    @allure.title("Неверный логин возвращает 404")
    @allure.description("Проверяем, что система вернёт код 404 при неправильном логине.")
    def test_login_courier_wrong_login_returns_404(self):
        courier_data = register_new_courier_and_return_login_password()
        password = courier_data[1]
        wrong_login = fake.user_name()
        payload = {
            "login": wrong_login,
            "password": password
        }
        response = requests.post(COURIER_LOGIN_URL, data=payload)

        assert response.status_code == 404, ERROR_LOGIN_COURIER_404.format(status_code=response.status_code)
        assert MESSAGE_COURIER_NOT_FOUND in response.json().get(MESSAGE_FIELD, "")
        login_response = login_courier(courier_data[0], password)
        courier_id = login_response.json().get(ID_FIELD)
        delete_courier(courier_id)

    @allure.title("Неверный пароль возвращает 404")
    @allure.description("Проверяем, что система вернёт код 404 при неправильном пароле.")
    def test_login_courier_wrong_password_returns_404(self):
        courier_data = register_new_courier_and_return_login_password()
        login = courier_data[0]
        wrong_password = fake.password()
        payload = {
            "login": login,
            "password": wrong_password
        }
        response = requests.post(COURIER_LOGIN_URL, data=payload)

        assert response.status_code == 404, ERROR_LOGIN_COURIER_404.format(status_code=response.status_code)
        assert MESSAGE_COURIER_NOT_FOUND in response.json().get(MESSAGE_FIELD, "")
        login_response = login_courier(login, courier_data[1])
        courier_id = login_response.json().get(ID_FIELD)
        delete_courier(courier_id)