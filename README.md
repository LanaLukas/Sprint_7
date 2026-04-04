# Sprint_7

API тесты для сервиса аренды самокатов.


Установить зависимости - `pip install -r requirements.txt`

Запуск тестов - `pytest -v`

Сгенерировать allure отчёт - `pytest -v --alluredir=allure_results`

Открыть отчёт - `allure serve allure_results`
___

Документация API: https://qa-scooter.praktikum-services.ru/docs/

Проверяемые ручки:

- `POST /api/v1/courier` - создание курьера
- `POST /api/v1/courier/login` - логин курьера
- `POST /api/v1/orders` - создание заказа
- `GET /api/v1/orders` - список заказов
