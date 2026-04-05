import requests
import allure
from faker import Faker
from test_url import CREATE_COURIER_URL, COURIER_LOGIN_URL, DELETE_COURIER_URL

fake = Faker()


@allure.step('Создаем курьера')
def register_new_courier_and_return_login_password():
    login_pass = []

    login = fake.user_name()
    password = fake.password()
    first_name = fake.first_name()

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(CREATE_COURIER_URL, data=payload)

    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)
        login_pass.append(response)

    return login_pass


@allure.step('Выполняем логин')
def login_courier(login, password):
    payload = {
        "login": login,
        "password": password
    }
    response = requests.post(COURIER_LOGIN_URL, data=payload)
    return response


@allure.step('Удаляем курьера')
def delete_courier(courier_id):
    requests.delete(DELETE_COURIER_URL.format(courier_id=courier_id))
