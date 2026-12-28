import json
import os
from datetime import datetime
import requests
from dotenv import load_dotenv
from src.utils import filter_by_date, get_date_range

load_dotenv()

STOCK_API_KEY = os.getenv("STOCK_API_KEY")


def get_greeting(dt):
    hour = dt.hour
    if 6 <= hour <= 11:
        return "Доброе утро"
    elif 12 <= hour <= 17:
        return "Добрый день"
    elif 18 <= hour <= 22:
        return "Добрый вечер"
    else:
        return "Доброй ночи"


def get_currency_rates(currencies):
    rates = []
    try:
        url = "https://open.er-api.com/v6/latest/RUB"
        response = requests.get(url, timeout=5)
        data = response.json().get("rates", {})
        for curr in currencies:
            rate = data.get(curr)
            if rate:
                rates.append({"currency": curr, "rate": round(1 / float(rate), 2)})
            else:
                rates.append({"currency": curr, "rate": 0.0})
    except Exception:
        for curr in currencies:
            rates.append({"currency": curr, "rate": 0.0})
    return rates


def get_stock_prices(stocks):
    """Цены акций через Finnhub с ключом из .env."""
    prices = []
    for stock in stocks:
        try:
            url = f"https://finnhub.io/api/v1/quote?symbol={stock}&token={STOCK_API_KEY}"
            response = requests.get(url, timeout=5)
            data = response.json()
            price = data.get("c")
            if price and float(price) > 0:
                prices.append({"stock": stock, "price": round(float(price), 2)})
            else:
                prices.append({"stock": stock, "price": 0.0})
        except Exception:
            prices.append({"stock": stock, "price": 0.0})
    return prices


def main_page(date_str, transactions, settings):
    dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    start_date, end_date = get_date_range(date_str)
    filtered = filter_by_date(transactions, start_date, end_date)

    greeting = get_greeting(dt)

    cards_sum = {}
    for t in filtered:
        card = str(t.get("Номер карты", ""))
        if card and card != "nan":
            last4 = card[-4:]
            amount = float(t.get("Сумма операции", 0) or 0)
            if amount < 0:
                cards_sum[last4] = cards_sum.get(last4, 0) + abs(amount)

    cards = []
    for last4, total in cards_sum.items():
        cards.append({
            "last_digits": last4,
            "total_spent": round(total, 2),
            "cashback": round(total / 100, 2)
        })

    sorted_trans = sorted(
        filtered,
        key=lambda x: abs(float(x.get("Сумма операции", 0) or 0)),
        reverse=True
    )[:5]

    top_transactions = []
    for t in sorted_trans:
        d = t.get("Дата операции")
        date_formatted = d.strftime("%d.%m.%Y") if hasattr(d, "strftime") else str(d)
        top_transactions.append({
            "date": date_formatted,
            "amount": round(abs(float(t.get("Сумма операции", 0) or 0)), 2),
            "category": t.get("Категория", ""),
            "description": t.get("Описание", "")
        })

    currencies = get_currency_rates(settings.get("user_currencies", []))
    stocks = get_stock_prices(settings.get("user_stocks", []))

    result = {
        "greeting": greeting,
        "cards": cards,
        "top_transactions": top_transactions,
        "currency_rates": currencies,
        "stock_prices": stocks
    }
    return json.dumps(result, ensure_ascii=False, indent=2)
