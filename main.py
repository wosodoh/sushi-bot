import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties

import config
from handlers import router


async def main():
    # Логирование поможет видеть ошибки в консоли
    logging.basicConfig(level=logging.INFO)
    print("🚀 Запуск бота ТуЯпона...", flush=True)

    # Инициализация с DefaultBotProperties
    default = DefaultBotProperties(parse_mode="HTML")
    bot = Bot(token=config.BOT_TOKEN, default=default)

    # Хранилище состояний (чтобы помнить корзину пользователя)
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Подключаем логику (хендлеры)
    dp.include_router(router)

    # Удаляем старые вебхуки и запускаем
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("🛑 Бот остановлен")