def calculate_final_price(base_price, discount=0, shipping_fee=0):
    if discount is None or discount.isalpha() or discount == ' ':
        discount = 0
    if shipping_fee is None or shipping_fee.isalpha() or shipping_fee == ' ':
        shipping_fee = 0
    final_price = float(base_price) - (float(base_price) * float(discount) / 100) + float(shipping_fee)
    print(f"Итоговая сумма заказа: {final_price}")
