# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0)

VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    """
    Рассчитывает итоговую стоимость заказа с учетом скидки, промокода и НДС.
    """
    items = order.get("items", [])
    if not items:
        return 0.0

    subtotal = 0.0
    for item in items:
        if item["price"] < 0 or item["qty"] <= 0:
            raise ValueError("Цена товара не может быть отрицательной, а количество должно быть больше 0")
        subtotal += item["price"] * item["qty"]

    # Клиентская скидка 10% при сумме > 5000 руб.
    discount = subtotal * 0.10 if subtotal > 5000 else 0.0

    # Дополнительная скидка 15% по промокоду PROMO2026 при базовой сумме от 10000 руб.
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        discount += subtotal * 0.15

    discounted_total = subtotal - discount

    # Начисление НДС 20% после всех скидок
    total_with_vat = discounted_total * (1 + VAT_RATE)

    return round(total_with_vat, 2)
