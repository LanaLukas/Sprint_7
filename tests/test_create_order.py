import pytest
import allure
import requests
import json

from test_url import ORDERS_URL
from test_data import (
    ORDER_DATA_BLACK,
    ORDER_DATA_GREY,
    ORDER_DATA_BOTH_COLORS,
    ORDER_DATA_NO_COLOR,
    ERROR_CREATE_ORDER_201,
    ERROR_CREATE_ORDER_TRACK,
    TRACK_FIELD
)


class TestCreateOrder:

    @pytest.mark.parametrize(
        "order_data, color_description",
        [
            (ORDER_DATA_BLACK, "BLACK"),
            (ORDER_DATA_GREY, "GREY"),
            (ORDER_DATA_BOTH_COLORS, "BLACK и GREY"),
            (ORDER_DATA_NO_COLOR, "без цвета"),
        ],
        ids=["color_black", "color_grey", "color_both", "color_none"],
    )
    @allure.title("Создание заказа с цветом: {color_description}")
    @allure.description("Проверяем, что при создании заказа можно указать цвет и тело ответа содержит track.")
    def test_create_order_with_color_returns_track(self, order_data, color_description):
        response = requests.post(ORDERS_URL, data=json.dumps(order_data))

        assert response.status_code == 201, \
            ERROR_CREATE_ORDER_201.format(status_code=response.status_code, text=response.text)
        response_json = response.json()
        assert TRACK_FIELD in response_json, ERROR_CREATE_ORDER_TRACK.format(response_json=response_json)