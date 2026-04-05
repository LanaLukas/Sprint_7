import pytest
from helper import register_new_courier_and_return_login_password, login_courier, delete_courier
from test_data import ID_FIELD


@pytest.fixture
def created_courier():
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data
    courier_id = login_courier(courier_data[0], courier_data[1]).json().get(ID_FIELD)
    delete_courier(courier_id)