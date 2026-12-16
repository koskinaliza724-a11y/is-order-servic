import unittest
from services.calculator import calculate_order_total
from services.exporter import generate_revenue_report

class TestOrderService(unittest.TestCase):
    def test_discount_and_vat_order(self):
        # Сумма 10000 (> 5000): скидка 10% -> 9000, НДС 20% -> 10800.0
        order = {"status": "completed", "items": [{"name": "Тест", "price": 10000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order), 10800.0)
            def test_promocode_2026(self):
        # Сумма 10000: скидка 10% (1000) + промокод 15% (1500) = 7500, + НДС 20% = 9000.0
        order = {"status": "completed", "promo": "PROMO2026", "items": [{"name": "Ноутбук", "price": 10000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order), 9000.0)

    def test_no_discount_under_5000(self):
        # Сумма 5000 (не строго больше 5000): без скидки, НДС 20% -> 6000.0
        order = {"status": "completed", "items": [{"name": "Тест", "price": 5000, "qty": 1}]}
        self.assertEqual(calculate_order_total(order), 6000.0)

    def test_negative_price_raises_error(self):
        order = {"status": "completed", "items": [{"name": "Брак", "price": -100, "qty": 1}]}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_empty_order_and_empty_list(self):
        self.assertEqual(calculate_order_total({"status": "completed", "items": []}), 0.0)
        report = generate_revenue_report([])
        self.assertEqual(report["total_revenue"], 0.0)
        self.assertEqual(report["average_check"], 0.0)

    def test_canceled_orders_ignored(self):
        orders = [
            {"status": "canceled", "items": [{"name": "Монитор", "price": 20000, "qty": 1}]},
            {"status": "completed", "items": [{"name": "Мышь", "price": 1000, "qty": 1}]}
        ]
        report = generate_revenue_report(orders)
        self.assertEqual(report["orders_processed"], 1)
        self.assertEqual(report["total_revenue"], 1200.0)

if __name__ == "__main__":
    unittest.main()
