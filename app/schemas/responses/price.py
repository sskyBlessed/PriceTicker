# app/schemas/responses/price.py

from fastapi import status

# Ответ для get_all_prices
all_prices_response = {
    status.HTTP_200_OK: {"description": "Список всех сохранённых цен валюты"},
    status.HTTP_404_NOT_FOUND: {"description": "Цены по указанной валюте не найдены"},
    status.HTTP_500_INTERNAL_SERVER_ERROR: {"description": "Ошибка сервера при получении данных"},
}

# Ответ для get_all_prices_by_time
all_by_time_response = {
    status.HTTP_200_OK: {"description": "Список цен валюты за указанный временной диапазон"},
    status.HTTP_404_NOT_FOUND: {"description": "Цены за указанный диапазон не найдены"},
    status.HTTP_422_UNPROCESSABLE_ENTITY: {"description": "Некорректный формат даты или диапазона"},
    status.HTTP_500_INTERNAL_SERVER_ERROR: {"description": "Ошибка сервера при получении данных"},
}

# Ответ для get_last_price
get_last_response = {
    status.HTTP_200_OK: {"description": "Последняя цена указанной валюты"},
    status.HTTP_404_NOT_FOUND: {"description": "Данные по валюте не найдены"},
    status.HTTP_500_INTERNAL_SERVER_ERROR: {"description": "Ошибка сервера при получении данных"},
}
