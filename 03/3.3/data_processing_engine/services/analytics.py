from collections import Counter


class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.product_quantity = Counter()
        self.product_revenue = Counter()
        self.category_revenue = Counter()

    def add_sale(self, sale):
        self.total_sales += 1

        # виручку рахуємо тільки для статусу completed
        if sale.status != "completed":
            return

        self.completed_sales += 1
        self.total_revenue += sale.revenue
        self.product_quantity[sale.product] += sale.quantity
        self.product_revenue[sale.product] += sale.revenue
        self.category_revenue[sale.category] += sale.revenue

    @property
    def average_check(self):
        # якщо завершених продажів немає, середній чек дорівнює 0
        if self.completed_sales == 0:
            return 0
        return self.total_revenue / self.completed_sales

    @staticmethod
    def _leader(counter):
        return counter.most_common(1)[0][0] if counter else "-"

    def build_report(self):
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.average_check:.2f}",
            "",
            f"Most popular product: {self._leader(self.product_quantity)}",
            f"Highest revenue category: {self._leader(self.category_revenue)}",
            "",
            "Top 5 products:",
        ]
        top_products = self.product_revenue.most_common(5)
        for number, (product, revenue) in enumerate(top_products, start=1):
            lines.append(f"{number}. {product} - {revenue:.2f}")
        lines.append("=====================================")

        return "\n".join(lines) + "\n"

    def save_report(self, file_path):
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(self.build_report(), encoding="utf-8")
