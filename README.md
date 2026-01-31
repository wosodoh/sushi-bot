import os

# Зміст майбутнього README
readme_content = """# 🍣 Sushi Delivery Bot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-2ca5e0?style=for-the-badge&logo=telegram)
![Google Sheets](https://img.shields.io/badge/Google%20Sheets-API-34a853?style=for-the-badge&logo=google-sheets)

A fully asynchronous Telegram bot for a sushi delivery service ("TuYapona").
The bot features a visual menu, a shopping cart system, and automated order processing via **Google Sheets** as a CRM.

---

## ✨ Features

* **📱 Visual Menu:** Interactive categories (Sets, Rolls, Maki, Drinks) with photos and descriptions.
* **🛒 Smart Cart:** Users can add items, view the summary, and clear the cart.
* **⚡ Async Architecture:** Built with `aiogram 3` for high performance.
* **📊 CRM Integration:** Orders are automatically logged into a Google Spreadsheet using `gspread`.
* **🆔 Order Tracking:** Generates unique order IDs based on previous entries.
* **📞 Contact Sharing:** Quick phone number sharing via a dedicated button.

## 🛠 Tech Stack

* **Language:** Python 3.10+
* **Framework:** [aiogram 3.x](https://docs.aiogram.dev/) (Asynchronous)
* **Database/CRM:** Google Sheets API (via `gspread` & `oauth2client`)
* **Configuration:** `python-dotenv` for environment variables management.

## 📂 Project Structure

```text
├── handlers.py        # Bot logic & message handlers
├── menu.py            # Static data for menu items (dict)
├── cart.py            # Logic for cart calculation & formatting
├── google_order.py    # Async wrapper for Google Sheets interaction
├── config.py          # Environment variables & configuration
├── inline.py          # Inline keyboards (buttons)
├── reply.py           # Reply keyboards (menu buttons)
└── main.py            # Entry point
