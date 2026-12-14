from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)


def main_menu_kb() -> ReplyKeyboardMarkup:
    """Головне меню бота підтримки покупки чаю."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="🍵 Каталог чаю"),
                KeyboardButton(text="🛒 Як замовити"),
            ],
            [
                KeyboardButton(text="🚚 Доставка і оплата"),
                KeyboardButton(text="🫖 Поради з вибору"),
            ],
            [
                KeyboardButton(text="❓ FAQ / Підтримка"),
                KeyboardButton(text="📞 Контакти"),
            ],
        ],
        resize_keyboard=True,
        input_field_placeholder="Обери розділ у меню 👇",
    )


def catalog_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-меню категорій чаю."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🌿 Зелений", callback_data="catalog:green"),
                InlineKeyboardButton(text="🍂 Чорний", callback_data="catalog:black"),
            ],
            [
                InlineKeyboardButton(text="🪷 Улун", callback_data="catalog:oolong"),
                InlineKeyboardButton(text="🪵 Пуер", callback_data="catalog:puer"),
            ],
            [
                InlineKeyboardButton(text="🌼 Трав'яний / Фруктовий", callback_data="catalog:herbal"),
                InlineKeyboardButton(text="🎁 Набори", callback_data="catalog:sets"),
            ],
        ]
    )


def tips_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-меню підбору чаю та порад із заварювання."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⚡ Для бадьорості", callback_data="tips:energy"),
                InlineKeyboardButton(text="🌙 Для релаксу", callback_data="tips:relax"),
            ],
            [
                InlineKeyboardButton(text="🎁 На подарунок", callback_data="tips:gift"),
                InlineKeyboardButton(text="🌡️ Як заварювати", callback_data="tips:brewing"),
            ],
        ]
    )


def order_inline_kb() -> InlineKeyboardMarkup:
    """Швидкі дії для оформлення замовлення."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🍵 Перейти до каталогу", callback_data="catalog:green")],
            [InlineKeyboardButton(text="💬 Оформити через менеджера", url="https://t.me/teahouse_support")],
        ]
    )


def support_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-кнопки для розділу підтримки покупців."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="📦 Де замовлення?", callback_data="support:track"),
                InlineKeyboardButton(text="🔄 Обмін / Повернення", callback_data="support:return"),
            ],
            [
                InlineKeyboardButton(text="💳 Оплата", callback_data="support:payment"),
                InlineKeyboardButton(text="⚖️ Фасування і термін", callback_data="support:packaging"),
            ],
            [InlineKeyboardButton(text="🎧 Написати менеджеру", url="https://t.me/teahouse_support")],
        ]
    )


def contacts_inline_kb() -> InlineKeyboardMarkup:
    """Інлайн-кнопки з контактами та посиланнями чайної крамниці."""
    # Замініть посилання нижче на реальні контакти вашого магазину
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Сайт крамниці", url="https://teahouse.example.com/")],
            [InlineKeyboardButton(text="🎧 Менеджер у Telegram", url="https://t.me/teahouse_support")],
            [
                InlineKeyboardButton(text="📢 Канал з новинками", url="https://t.me/teahouse_ua"),
                InlineKeyboardButton(text="📸 Instagram", url="https://instagram.com/teahouse_ua"),
            ],
        ]
    )
