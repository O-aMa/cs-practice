import csv
from datetime import datetime


def parse_date(value):
    """Пробует несколько форматов даты, встречающихся в файле."""
    for fmt in ("%d-%m-%Y", "%m/%d/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(value.strip(), fmt)
        except ValueError:
            continue
    raise ValueError(f"Не удалось разобрать дату: {value}")


def read_csv(path):
    rows = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "date": parse_date(r["Order Date"]),
                "category": r["Category"].strip(),
                "city": r["City"].strip(),
                "sales": float(r["Sales"]),
                "discount": float(r["Discount"]),
                "profit": float(r["Profit"]),
            })
    return rows