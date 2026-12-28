from src.services import investment_bank


def test_investment_bank():
    transactions = [
        {"Дата операции": "15.12.2021 10:00:00", "Сумма операции": -1712.0},
        {"Дата операции": "16.12.2021 12:00:00", "Сумма операции": -100.0}
    ]
    assert investment_bank("2021-12", transactions, 50) == 38.0