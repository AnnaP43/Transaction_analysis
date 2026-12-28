from datetime import datetime

from src.utils import filter_by_date, get_date_range


def test_get_date_range():
    start, end = get_date_range("2021-12-21 14:30:00")
    assert start.day == 1
    assert start.month == 12
    assert end.day == 21

def test_filter_by_date():
    transactions = [
        {"Дата операции": "15.12.2021 10:00:00"},
        {"Дата операции": "25.12.2021 10:00:00"},
    ]
    start = datetime(2021, 12, 1)
    end = datetime(2021, 12, 21, 23, 59, 59)
    result = filter_by_date(transactions, start, end)
    assert len(result) == 1