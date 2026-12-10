from pathlib import Path

from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales.csv"
REPORT_FILE = BASE_DIR / "reports" / "sales_report.txt"


def main():
    analytics = SalesAnalytics()

    for rows in read_sales(DATA_FILE):
        for row in rows:
            try:
                sale = Sale(row)
            except ValueError as error:
                print(f"Пропущено рядок з id={row.get('id')}: {error}")
                continue

            analytics.add_sale(sale)

    analytics.save_report(REPORT_FILE)

    print(f"Спроб створити замовлення: {Sale.total_attempts}")
    print(f"Успішно створено замовлень: {Sale.successful_sales}")
    print(f"Звіт збережено: {REPORT_FILE}")


if __name__ == "__main__":
    main()
