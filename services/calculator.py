# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.2.1)

VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    """
    Рассчитывает итоговую стоимость заказа с учетом скидки и НДС.
    """
    items = order.get("items", [])
    if not items:
        return 0.0

    subtotal = 0.0
    for item in items:
        if item["price"] < 0 or item["qty"] <= 0:
            raise ValueError("Цена товара не может быть отрицательной, а количество должно быть больше 0")
        subtotal += item["price"] * item["qty"]

    # Сначала применяем скидку 10%, если сумма строго больше 5000 руб.
    discounted_total = subtotal * 0.90 if subtotal > 5000 else subtotal

    # Затем начисляем НДС 20%
    total_with_vat = discounted_total * (1 + VAT_RATE)

    return round(total_with_vat, 2)
