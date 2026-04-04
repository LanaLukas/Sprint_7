import allure
import requests
from faker import Faker

from test_url import CREATE_COURIER_URL
from test_data import (
    ERROR_CREATE_COURIER_201,
    ERROR_CREATE_COURIER_400,
    ERROR_CREATE_COURIER_409,
    ERROR_CREATE_COURIER_OK,
    MESSAGE_NOT_ENOUGH_DATA,
    MESSAGE_LOGIN_ALREADY_USED,
    OK_FIELD,
    ID_FIELD,
    MESSAGE_FIELD
)
from helper import (
    register_new_courier_and_return_login_password,
    login_courier,
    delete_courier,
)

fake = Faker()


class TestCreateCourier:

    @allure.title("Создание курьера возвращает ok=True")
    @allure.description("Проверяем, что курьера можно создать и успешный запрос возвращает ok=True, статус 201.")
    def test_create_courier_returns_ok_true(self):
        login = fake.user_name()
        password = fake.password()
        first_name = fake.first_name()

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 201, ERROR_CREATE_COURIER_201.format(status_code=response.status_code)
        response_json = response.json()
        assert response_json.get(OK_FIELD) is True, ERROR_CREATE_COURIER_OK.format(response_json=response_json)

        login_response = login_courier(login, password)
        courier_id = login_response.json().get(ID_FIELD)
        delete_courier(courier_id)

    @allure.title("Дубликат курьера возвращает 409")
    @allure.description("Проверяем, что при попытке создать курьера с уже существующим логином возвращается ошибка 409.")
    def test_create_duplicate_courier_returns_409(self):
        login_pass = register_new_courier_and_return_login_password()
        login, password, first_name = login_pass[0], login_pass[1], login_pass[2]

        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 409, ERROR_CREATE_COURIER_409.format(status_code=response.status_code)
        assert MESSAGE_LOGIN_ALREADY_USED in response.json().get(MESSAGE_FIELD, "")

        login_response = login_courier(login, password)
        courier_id = login_response.json().get(ID_FIELD)
        delete_courier(courier_id)

    @allure.title("Без login возвращает 400")
    @allure.description("Проверяем, что запрос без поля login возвращает код 400.")
    def test_create_courier_without_login_returns_400(self):
        payload = {
            "password": fake.password(),
            "firstName": fake.first_name()
        }
        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 400, ERROR_CREATE_COURIER_400.format(status_code=response.status_code)
        assert MESSAGE_NOT_ENOUGH_DATA in response.json().get(MESSAGE_FIELD, "")

    @allure.title("Без password возвращает 400")
    @allure.description("Проверяем, что запрос без поля password возвращает код 400.")
    def test_create_courier_without_password_returns_400(self):
        payload = {
            "login": fake.user_name(),
            "firstName": fake.first_name()
        }
        response = requests.post(CREATE_COURIER_URL, data=payload)

        assert response.status_code == 400, ERROR_CREATE_COURIER_400.format(status_code=response.status_code)
        assert MESSAGE_NOT_ENOUGH_DATA in response.json().get(MESSAGE_FIELD, "")