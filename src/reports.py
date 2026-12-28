import json
from datetime import datetime


def spending_by_category(transactions, category, date=None):
    """Отчет: траты по категории за последние 3 месяца."""
    if date is None:
        end_date = datetime.now()
    else:
        end_date = datetime.strptime(date, "%Y-%m-%d %H:%M:%S")

    # Вычисляем дату 3 месяца назад
    month = end_date.month - 3
    year = end_date.year
    if month <= 0:
        month += 12
        year -= 1
    start_date = end_date.replace(year=year, month=month)

    total = 0
    for t in transactions:
        d = t.get("Дата операции")
        if isinstance(d, str):
            d = datetime.strptime(d, "%d.%m.%Y %H:%M:%S")
        if start_date <= d <= end_date and t.get("Категория") == category:
            amount = float(t.get("Сумма операции", 0) or 0)
            if amount < 0:
                total += abs(amount)

    return json.dumps(
        {"category": category, "total_spent": round(total)},
        ensure_ascii=False,
        indent=2
    )
