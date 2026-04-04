import allure
import requests

from test_url import ORDERS_URL
from test_data import (
    ERROR_GET_ORDERS_200,
    ERROR_GET_ORDERS_KEY,
    ERROR_ORDERS_NOT_LIST,
    ORDERS_FIELD
)


class TestGetOrdersList:

    @allure.title("Получение списка заказов")
    @allure.description("Проверяем, что в теле ответа возвращается список заказов.")
    def test_get_orders_list_returns_list(self):
        response = requests.get(ORDERS_URL)

        assert response.status_code == 200, ERROR_GET_ORDERS_200.format(status_code=response.status_code)
        response_json = response.json()
        assert ORDERS_FIELD in response_json, ERROR_GET_ORDERS_KEY.format(response_json=response_json)
        assert isinstance(response_json[ORDERS_FIELD], list), ERROR_ORDERS_NOT_LIST