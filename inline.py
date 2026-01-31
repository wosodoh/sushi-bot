from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def menu_nav_kb(item_id: int, category: str):
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="◀️", callback_data=f"menu:back:{category}:{item_id}"),
            InlineKeyboardButton(text="➕ В кошик", callback_data=f"cart:add:{item_id}"),
            InlineKeyboardButton(text="▶️", callback_data=f"menu:next:{category}:{item_id}")
        ]
    ])

clear_cart_kb = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🗑 Очистити', callback_data='cart:clear')],
    [InlineKeyboardButton(text='✅ Надіслати замовлення', callback_data='cart:send')],
])

inline_kb_category = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Сети", callback_data="category:Сети")],
    [InlineKeyboardButton(text="Класичні роли", callback_data="category:Класичні роли")],
    [InlineKeyboardButton(text="Макі", callback_data="category:Макі")],
    [InlineKeyboardButton(text="Напої", callback_data="category:Напої")]
])