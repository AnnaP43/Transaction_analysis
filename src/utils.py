from datetime import datetime
import pandas as pd


def load_transactions(file_path):
    """Читает Excel-файл и возвращает список словарей (транзакций)."""
    df = pd.read_excel(file_path)
    df['Дата операции'] = pd.to_datetime(df['Дата операции'], dayfirst=True, errors='coerce')
    df = df.fillna("")
    return df.to_dict(orient='records')


def get_date_range(date_str):
    """Принимает строку '2021-12-21 14:30:00'.Возвращает начало месяца и конец указанного дня."""
    dt = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
    start_date = dt.replace(day=1, hour=0, minute=0, second=0)
    end_date = dt.replace(hour=23, minute=59, second=59)
    return start_date, end_date


def filter_by_date(transactions, start_date, end_date):
    """Оставляет только транзакции внутри диапазона дат."""
    result = []
    for t in transactions:
        d = t.get('Дата операции')
        if isinstance(d, str):
            d = pd.to_datetime(d, dayfirst=True, errors='coerce')
        if pd.notna(d) and start_date <= d.to_pydatetime() <= end_date:
            result.append(t)
    return result
