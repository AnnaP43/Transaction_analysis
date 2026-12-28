import json
from datetime import datetime


def cashback_categories(data, year, month):
    """Анализ кешбэка по категориям за указанный месяц. Возвращает JSON вида {"Категория": сумма_кешбэка}."""
    sums = {}
    for t in data:
        d = t.get("Дата операции")
        if isinstance(d, str):
            d = datetime.strptime(d, "%d.%m.%Y %H:%M:%S")
        if d.year == year and d.month == month:
            amount = float(t.get("Сумма операции", 0) or 0)
            if amount < 0:
                cat = t.get("Категория", "Без категории")
                sums[cat] = sums.get(cat, 0) + abs(amount)

    result = {}
    for cat, total in sums.items():
        result[cat] = int(round(total / 100))
    return json.dumps(result, ensure_ascii=False, indent=2)


def investment_bank(month, transactions, limit):
    """Инвесткопилка: округляет траты до порога limit и возвращает сумму сдачи."""
    savings = 0
    for t in transactions:
        d = t.get("Дата операции")
        if isinstance(d, str):
            d = datetime.strptime(d, "%d.%m.%Y %H:%M:%S")
        if d.strftime("%Y-%m") == month:
            amount = float(t.get("Сумма операции", 0) or 0)
            if amount < 0:
                abs_amount = abs(amount)
                remainder = abs_amount % limit
                if remainder != 0:
                    savings += limit - remainder
    return round(savings, 2)
