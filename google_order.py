import asyncio
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
from config import GOOGLE_CREDS_PATH, GOOGLE_SHEET_URL


async def add_order_async(user_fullname, phone, cart, menu, compact_order, total):
    """Асинхронно запускает запись в таблицу, чтобы не тормозить бота"""
    return await asyncio.to_thread(_send_order_sync, user_fullname, phone, cart, menu, compact_order, total)


def _send_order_sync(user_fullname, phone, cart, menu, compact_order, total):
    # Авторизация
    scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
    creds = ServiceAccountCredentials.from_json_keyfile_name(GOOGLE_CREDS_PATH, scope)
    client = gspread.authorize(creds)

    # Открытие таблицы по URL
    sheet = client.open_by_url(GOOGLE_SHEET_URL).sheet1

    # Получаем ВСЕ данные из столбца J (номер заказа)
    try:
        # Получаем все значения из столбца J (10-й столбец)
        all_order_numbers = sheet.col_values(10)  # Колонка J = 10
    except:
        all_order_numbers = []

    # Удаляем заголовок если есть
    if all_order_numbers and all_order_numbers[0] in ["№ заказа", "№ замовлення"]:
        all_order_numbers = all_order_numbers[1:]

    # Ищем максимальный номер заказа среди чисел
    max_order_number = 0
    for cell_value in all_order_numbers:
        if cell_value:  # Проверяем, что ячейка не пустая
            try:
                # Пытаемся преобразовать в число
                num = int(float(str(cell_value).strip()))
                if num > max_order_number:
                    max_order_number = num
            except (ValueError, TypeError):
                # Если не число, пропускаем
                continue

    # Новый номер заказа = максимальный + 1
    order_id = max_order_number + 1

    # Подготовка данных
    now = datetime.now()

    # Вместо нескольких строк - одна строка с компактным представлением
    row = [
        "",  # Пустой номер строки
        user_fullname,
        phone,
        now.strftime("%d.%m.%Y"),
        now.strftime("%H:%M"),
        compact_order,  # Компактное представление всех позиций
        "",  # Количество (не используем)
        "",  # Цена (не используем)
        total,  # Общая сумма
        order_id  # Номер заказа как число
    ]

    sheet.append_row(row, value_input_option="USER_ENTERED")

    # Добавляем пустую строку для разделения заказов
    sheet.append_row([""] * 10, value_input_option="USER_ENTERED")

    return order_id