from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

request_contact_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="📱 Надіслати номер", request_contact=True)]],
    resize_keyboard=True,
    one_time_keyboard=True
)

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Меню 🍣")],
        [KeyboardButton(text="Кошик 🧺"), KeyboardButton(text="Хто ми 💭")]
    ],
    resize_keyboard=True
)