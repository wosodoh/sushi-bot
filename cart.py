def show_cart(cart: dict, menu: dict) -> str:
    text = "<b>🧺 Ваш кошик:</b>\n\n"
    total = 0

    for item_id, qty in cart.items():
        item = menu.get(int(item_id)) # Приводим ключ к int на всякий случай
        if not item:
            continue

        price = item["price"]
        name = item["name"]
        sum_item = price * qty
        total += sum_item

        text += f"• {name} × {qty} = {sum_item} грн\n"

    text += f"\n<b>РАЗОМ:</b> {total} грн"
    return text