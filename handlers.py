from aiogram import Router, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import InputMediaPhoto

# Импорты наших модулей
from menu import menu
import inline
import reply
from show_about_us_text import about_us_text
from cart import show_cart
import google_order

router = Router()


# Состояния для оформления заказа
class OrderState(StatesGroup):
    waiting_for_phone = State()


# --- СТАРТ ---
@router.message(Command("start"))
async def cmd_start(message: types.Message):
    # Отправляем фото
    await message.answer_photo(
        photo="https://i.ibb.co/MxH3LZ4L/photo-2026-01-15-02-57-41.jpg",
        caption=f"Вітаю, {message.from_user.first_name}! 🍣\nЯ бот доставки ТуЯпона.",
        reply_markup=reply.main_keyboard
    )


@router.message(F.text == "Хто ми 💭")
async def text_about(message: types.Message):
    await message.answer(about_us_text(), disable_web_page_preview=True)


# --- МЕНЮ: ВЫБОР КАТЕГОРИИ ---
@router.message(F.text == "Меню 🍣")
async def text_menu(message: types.Message):
    await message.answer("Оберіть категорію:", reply_markup=inline.inline_kb_category)


# --- ПОКАЗ ТОВАРА (ПЕРВОГО В КАТЕГОРИИ) ---
@router.callback_query(F.data.startswith("category:"))
async def callback_category(callback: types.CallbackQuery):
    category_name = callback.data.split(":")[1]

    items = [k for k, v in menu.items() if v['category'] == category_name]

    if not items:
        await callback.answer("У цій категорії поки пусто 😔")
        return

    first_item_id = items[0]
    item = menu[first_item_id]

    caption = f"<b>{item['name']}</b>\n\n{item['description']}\n\n💰 {item['price']} грн"

    await callback.message.answer_photo(
        photo=item['image'],
        caption=caption,
        reply_markup=inline.menu_nav_kb(first_item_id, category_name)
    )
    await callback.answer()


# --- ЛИСТАЛКА ТОВАРОВ (ВПЕРЕД/НАЗАД) ---
@router.callback_query(F.data.startswith("menu:"))
async def callback_nav(callback: types.CallbackQuery):
    # data: menu:next:Category:ItemID
    parts = callback.data.split(":")
    action = parts[1]
    category = parts[2]
    current_id = int(parts[3])

    items = [k for k, v in menu.items() if v['category'] == category]

    try:
        cur_index = items.index(current_id)
    except ValueError:
        cur_index = 0

    if action == "next":
        new_index = (cur_index + 1) % len(items)
    elif action == "back":
        new_index = (cur_index - 1) % len(items)
    else:
        new_index = cur_index

    new_id = items[new_index]
    item = menu[new_id]

    caption = f"<b>{item['name']}</b>\n\n{item['description']}\n\n💰 {item['price']} грн"

    # Изменяем только медиа и клавиатуру, чтобы не мигало
    try:
        media = InputMediaPhoto(media=item['image'], caption=caption, parse_mode="HTML")
        await callback.message.edit_media(
            media=media,
            reply_markup=inline.menu_nav_kb(new_id, category)
        )
    except Exception:
        await callback.answer()  # Если картинка та же самая


# --- ДОБАВЛЕНИЕ В КОРЗИНУ ---
@router.callback_query(F.data.startswith("cart:add:"))
async def add_to_cart(callback: types.CallbackQuery, state: FSMContext):
    item_id = int(callback.data.split(":")[2])
    item_name = menu[item_id]['name']

    data = await state.get_data()
    cart = data.get("cart", {})

    cart[item_id] = cart.get(item_id, 0) + 1
    await state.update_data(cart=cart)

    await callback.answer(f"✅ {item_name} додано (всього: {cart[item_id]} шт)")


# --- ПРОСМОТР КОРЗИНЫ ---
@router.message(F.text == "Кошик 🧺")
async def show_cart_handler(message: types.Message, state: FSMContext):
    data = await state.get_data()
    cart = data.get("cart", {})

    if not cart:
        await message.answer("Ваш кошик порожній 🕸")
        return

    text = show_cart(cart, menu)
    await message.answer(text, reply_markup=inline.clear_cart_kb)


# --- ОЧИСТКА КОРЗИНЫ ---
@router.callback_query(F.data == "cart:clear")
async def clear_cart(callback: types.CallbackQuery, state: FSMContext):
    await state.update_data(cart={})
    await callback.message.edit_text("Кошик очищено 🗑", reply_markup=None)


# --- ОФОРМЛЕНИЕ ЗАКАЗА ---
@router.callback_query(F.data == "cart:send")
async def start_order(callback: types.CallbackQuery, state: FSMContext):
    await callback.message.answer("📞 Надішліть номер телефону (кнопкою або текстом):",
                                  reply_markup=reply.request_contact_kb)
    await state.set_state(OrderState.waiting_for_phone)
    await callback.answer()


@router.message(OrderState.waiting_for_phone)
async def process_order(message: types.Message, state: FSMContext):
    if message.contact:
        phone = message.contact.phone_number
    else:
        phone = message.text

    data = await state.get_data()
    cart = data.get("cart", {})

    if not cart:
        await message.answer("Кошик пустий, помилка.")
        await state.clear()
        return

    # Создаем компактное представление заказа
    items_text = []
    total = 0

    for item_id, qty in cart.items():
        item = menu.get(int(item_id))
        if item:
            item_total = item['price'] * qty
            total += item_total
            items_text.append(f"{item['name']} ×{qty} = {item_total} грн")

    compact_order = "\n".join(items_text)

    status_msg = await message.answer("⏳ Відправляю замовлення...")

    try:
        order_num = await google_order.add_order_async(
            user_fullname=message.from_user.full_name,
            phone=phone,
            cart=cart,
            menu=menu,
            compact_order=compact_order,  # Передаем компактное представление
            total=total  # Передаем общую сумму
        )
        if order_num:
            await status_msg.edit_text(
                f"✅ <b>Замовлення №{order_num} прийнято!</b>\n\n"
                f"{compact_order}\n\n"
                f"<b>РАЗОМ:</b> {total} грн\n\n"
                f"Ми скоро зв'яжемось з вами."
            )
            await state.clear()
            await message.answer("Головне меню 👇", reply_markup=reply.main_keyboard)
        else:
            await status_msg.edit_text("❌ Помилка з'єднання з таблицею.")
    except Exception as e:
        await status_msg.edit_text(f"❌ Сталася помилка: {e}")