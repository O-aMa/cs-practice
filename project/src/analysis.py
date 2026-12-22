from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from load_data import read_csv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "source.csv"
RESULTS = ROOT / "results"
CHARTS = ROOT / "charts"

RESULTS.mkdir(exist_ok=True)
CHARTS.mkdir(exist_ok=True)


def total_sales(rows):
    return sum(r["sales"] for r in rows)


def sales_by_category(rows):
    result = {}
    for r in rows:
        result[r["category"]] = result.get(r["category"], 0) + r["sales"]
    return result


def sales_by_city(rows):
    result = {}
    for r in rows:
        result[r["city"]] = result.get(r["city"], 0) + r["sales"]
    return result


def sales_by_month(rows):
    result = {}
    for r in rows:
        key = (r["date"].year, r["date"].month)
        result[key] = result.get(key, 0) + r["sales"]
    return result


def average_margin(rows):
    """Новое число: средняя рентабельность (Profit / Sales)."""
    return sum(r["profit"] / r["sales"] for r in rows) / len(rows)


def main():
    rows = read_csv(DATA)

    by_category = sales_by_category(rows)
    by_city = sales_by_city(rows)
    by_month = sales_by_month(rows)

    best_category = max(by_category, key=by_category.get)
    best_month = max(by_month, key=by_month.get)

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Общая выручка (Sales): {total_sales(rows):,.0f}".replace(",", " "),
        f"Самая доходная категория: {best_category}",
        f"Выручка по месяцам: " + ", ".join(
            f"{y}-{m:02d}: {v:,.0f}".replace(",", " ")
            for (y, m), v in sorted(by_month.items())
        ),
        f"Выручка в городе {best_month[0] if False else ''}",
        f"Средняя рентабельность (Profit / Sales): {average_margin(rows):.2%}",
    ]

    # Сравнение двух городов: берём два города с наибольшей выручкой
    top_cities = sorted(by_city, key=by_city.get, reverse=True)[:2]
    if len(top_cities) == 2:
        c1, c2 = top_cities
        lines.append(
            f"Сравнение городов: {c1} — {by_city[c1]:,.0f}, "
            f"{c2} — {by_city[c2]:,.0f}".replace(",", " ")
        )

    text = "\n".join(lines)
    print(text)
    (RESULTS / "answers.txt").write_text(text, encoding="utf-8")

    # NumPy
    sales = np.array([r["sales"] for r in rows], dtype=float)
    profit = np.array([r["profit"] for r in rows], dtype=float)

    print("\nNumPy:")
    print("shape:", sales.shape)
    print("mean, max:", sales.mean(), sales.max())

    above_average = sales[sales > sales.mean()]
    print("выше среднего:", len(above_average))

    table = np.column_stack([sales, profit])
    print("table shape:", table.shape)
    print(table[:3, :2])

    # График 1: линия по месяцам
    months = sorted(by_month)
    labels = [f"{y}-{m:02d}" for y, m in months]
    values = [by_month[key] for key in months]

    fig, ax = plt.subplots(figsize=(14, 6))
    ax.plot(labels, values, marker="o")
    step = max(1, len(labels) // 12)
    ax.set_xticks(range(0, len(labels), step))
    ax.set_xticklabels(labels[::step], rotation=45, ha="right")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Sales, руб.")
    fig.savefig(CHARTS / "monthly_sales.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 2: столбцы по категориям
    categories = sorted(by_category)
    cat_values = [by_category[c] for c in categories]

    fig, ax = plt.subplots()
    ax.bar(categories, cat_values)
    ax.tick_params(axis="x", rotation=45)
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Sales, руб.")
    fig.savefig(CHARTS / "by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 3: гистограмма
    fig, ax = plt.subplots()
    ax.hist(sales, bins=20)
    ax.set_title("Распределение Sales")
    ax.set_xlabel("Sales, руб.")
    ax.set_ylabel("Количество строк")
    fig.savefig(CHARTS / "sales_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # График 4: scatter
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.scatter(sales, profit, s=5, alpha=0.3)
    ax.set_title("Sales и Profit")
    ax.set_xlabel("Sales, руб.")
    ax.set_ylabel("Profit, руб.")
    fig.savefig(CHARTS / "sales_profit_scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()