import json
from datetime import datetime
from unittest.mock import patch

from src.views import (get_currency_rates, get_greeting, get_stock_prices,
                       main_page)


def test_greeting():
    assert get_greeting(datetime(2021, 12, 21, 8, 0)) == "Доброе утро"
    assert get_greeting(datetime(2021, 12, 21, 14, 0)) == "Добрый день"
    assert get_greeting(datetime(2021, 12, 21, 20, 0)) == "Добрый вечер"
    assert get_greeting(datetime(2021, 12, 21, 2, 0)) == "Доброй ночи"

@patch("src.views.requests.get")
def test_currency_rates(mock_get):
    mock_get.return_value.json.return_value = {"rates": {"USD": 0.01}}
    result = get_currency_rates(["USD"])
    assert result == [{"currency": "USD", "rate": 100.0}]

@patch("src.views.requests.get")
def test_currency_rates_error(mock_get):
    mock_get.side_effect = Exception("API error")
    result = get_currency_rates(["USD"])
    assert result == [{"currency": "USD", "rate": 0.0}]

@patch("src.views.requests.get")
def test_stock_prices(mock_get):
    mock_get.return_value.json.return_value = {"c": 150.5}
    result = get_stock_prices(["AAPL"])
    assert result == [{"stock": "AAPL", "price": 150.5}]

@patch("src.views.requests.get")
def test_stock_prices_error(mock_get):
    mock_get.side_effect = Exception("API error")
    result = get_stock_prices(["AAPL"])
    assert result == [{"stock": "AAPL", "price": 0.0}]

@patch("src.views.get_currency_rates", return_value=[{"currency": "USD", "rate": 90.0}])
@patch("src.views.get_stock_prices", return_value=[{"stock": "AAPL", "price": 150.0}])
def test_main_page(mock_stocks, mock_currencies):
    transactions = [
        {"Дата операции": "15.12.2021 10:00:00", "Сумма операции": -1000.0, "Номер карты": "*1234", "Категория": "Супермаркеты", "Описание": "Магнит"},
        {"Дата операции": "16.12.2021 12:00:00", "Сумма операции": 500.0, "Номер карты": "*1234", "Категория": "Пополнение", "Описание": "Перевод"},
    ]
    settings = {"user_currencies": ["USD"], "user_stocks": ["AAPL"]}
    result = json.loads(main_page("2021-12-21 14:30:00", transactions, settings))
    assert result["greeting"] == "Добрый день"
    assert result["cards"][0]["last_digits"] == "1234"