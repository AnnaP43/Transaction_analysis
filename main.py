import json

from src.reports import spending_by_category
from src.services import cashback_categories, investment_bank
from src.utils import load_transactions
from src.views import main_page

# Загрузка данных
transactions = load_transactions("data/operations.xlsx")
with open("user_settings.json", "r", encoding="utf-8") as f:
    settings = json.load(f)

# 1. Главная
print("=== Главная ===")
print(main_page("2021-12-21 14:30:00", transactions, settings))

# 2. Кешбэк
print("\n=== Кешбэк ===")
print(cashback_categories(transactions, 2021, 12))

# 3. Инвесткопилка
print("\n=== Инвесткопилка ===")
print(investment_bank("2021-12", transactions, 50))

# 4. Отчет
print("\n=== Отчет по категории ===")
print(spending_by_category(transactions, "Супермаркеты", "2021-12-21 14:30:00"))
