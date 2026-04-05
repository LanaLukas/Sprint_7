ORDER_DATA_BLACK = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Пушкина, д. 10",
    "metroStation": 4,
    "phone": "+79991234567",
    "rentTime": 5,
    "deliveryDate": "2026-04-05",
    "comment": "Позвонить за час",
    "color": ["BLACK"]
}

ORDER_DATA_GREY = {
    "firstName": "Пётр",
    "lastName": "Петров",
    "address": "Москва, ул. Лермонтова, д. 5",
    "metroStation": 7,
    "phone": "+79998887766",
    "rentTime": 3,
    "deliveryDate": "2026-04-10",
    "comment": "Не звонить",
    "color": ["GREY"]
}

ORDER_DATA_BOTH_COLORS = {
    "firstName": "Сергей",
    "lastName": "Сергеев",
    "address": "Москва, ул. Гоголя, д. 1",
    "metroStation": 12,
    "phone": "+79995554433",
    "rentTime": 1,
    "deliveryDate": "2026-04-15",
    "comment": "",
    "color": ["BLACK", "GREY"]
}

ORDER_DATA_NO_COLOR = {
    "firstName": "Алексей",
    "lastName": "Алексеев",
    "address": "Москва, ул. Толстого, д. 20",
    "metroStation": 1,
    "phone": "+79990001122",
    "rentTime": 2,
    "deliveryDate": "2026-04-20",
    "comment": "Домофон не работает"
}

ERROR_CREATE_COURIER_201 = "Ожидался код 201, получен {status_code}"
ERROR_CREATE_COURIER_400 = "Ожидался код 400, получен {status_code}"
ERROR_CREATE_COURIER_409 = "Ожидался код 409, получен {status_code}"
ERROR_CREATE_COURIER_OK = "Ответ не содержит ok: {response_json}"

ERROR_LOGIN_COURIER_200 = "Ожидался код 200, получен {status_code}"
ERROR_LOGIN_COURIER_400 = "Ожидался код 400, получен {status_code}"
ERROR_LOGIN_COURIER_404 = "Ожидался код 404, получен {status_code}"
ERROR_LOGIN_COURIER_ID = "Ответ не содержит id"

ERROR_CREATE_ORDER_201 = "Ожидался код 201, получен {status_code}. Ответ: {text}"
ERROR_CREATE_ORDER_TRACK = "Ответ не содержит track: {response_json}"

ERROR_GET_ORDERS_200 = "Ожидался код 200, получен {status_code}"
ERROR_GET_ORDERS_KEY = "Ответ не содержит ключ 'orders': {response_json}"

ERROR_ORDERS_NOT_LIST = "Значение 'orders' должно быть списком"

MESSAGE_NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
MESSAGE_NOT_ENOUGH_DATA_LOGIN = "Недостаточно данных для входа"
MESSAGE_LOGIN_ALREADY_USED = "Этот логин уже используется"
MESSAGE_COURIER_NOT_FOUND = "Учетная запись не найдена"

TRACK_FIELD = "track"
OK_FIELD = "ok"
ID_FIELD = "id"
MESSAGE_FIELD = "message"
ORDERS_FIELD = "orders"