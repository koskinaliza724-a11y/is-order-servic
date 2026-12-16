# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0)

VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    """
    Рассчитывает итоговую стоимость заказа с учетом скидки и НДС.
    """
    items = order.get("items", [])
    subtotal = 0.0
    for item in items:
        subtotal += item["price"] * item["qty"]

    total_with_vat = subtotal * (1 + VAT_RATE)

    if subtotal > 5000:
        total_with_vat = total_with_vat * 0.90

    # Поддержка промокода PROMO2026 (доп. скидка 15% от базовой суммы при сумме от 10000 руб.)
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        total_with_vat -= (subtotal * 0.15) * (1 + VAT_RATE)

    return round(total_with_vat, 2)
