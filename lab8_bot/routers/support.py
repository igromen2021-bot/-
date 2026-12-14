from aiogram import F, Router
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import CallbackQuery, Message

from keyboards import main_menu_kb, support_inline_kb

router = Router(name="support")

SUPPORT_FAQ_TEXTS: dict[str, str] = {
    "track": (
        "📦 <b>Де моє замовлення?</b>\n\n"
        "Після відправки ми надсилаємо номер ТТН у Telegram або SMS до <b>19:00</b> того ж дня.\n\n"
        "• Якщо ТТН ще не прийшла — перевір, чи було замовлення підтверджено до 16:00.\n"
        "• Якщо минуло понад 24 години, напиши менеджеру номер замовлення або телефон, "
        "і ми одразу перевіримо статус посилки 👇"
    ),
    "return": (
        "🔄 <b>Обмін та повернення</b>\n\n"
        "• Якщо приїхав не той сорт або пошкоджена упаковка — ми <b>безкоштовно</b> "
        "замінимо товар або повернемо кошти.\n"
        "• Зроби фото посилки та накладної протягом 24 годин після отримання й надішли менеджеру.\n"
        "• Харчові продукти належної якості після розкриття упаковки поверненню не підлягають "
        "згідно із законодавством України."
    ),
    "payment": (
        "💳 <b>Питання щодо оплати</b>\n\n"
        "• Оплатив за реквізитами IBAN? Надішли скриншот квитанції менеджеру — "
        "так ми швидше передамо замовлення на пакування.\n"
        "• Не проходить онлайн-оплата? Спробуй іншу картку, перевір ліміт на інтернет-платежі "
        "або обери післяплату при отриманні."
    ),
    "packaging": (
        "⚖️ <b>Фасування та свіжість чаю</b>\n\n"
        "• Весь чай фасуємо безпосередньо перед відправкою у світлонепроникні дой-паки із zip-замком.\n"
        "• На кожній пачці вказані назва сорту, дата фасування та рекомендована температура заварювання.\n"
        "• Рекомендований термін зберігання: зелений та улун — до 12 місяців, чорний і трав'яний — "
        "до 18 місяців, пуер — без обмежень за правильних умов."
    ),
}


@router.message(Command("support"))
@router.message(F.text == "❓ FAQ / Підтримка")
async def faq_and_support(message: Message) -> None:
    await message.answer(
        "❓ <b>Підтримка покупців (FAQ)</b>\n\n"
        "Обери тему, яка тебе цікавить, або напиши напряму нашому менеджеру — "
        "допоможемо з вибором чаю, оплатою чи статусом посилки 👇",
        reply_markup=support_inline_kb(),
    )


@router.callback_query(F.data.startswith("support:"))
async def support_faq_callback(callback: CallbackQuery) -> None:
    if not callback.data or not callback.message:
        return

    topic = callback.data.split(":", maxsplit=1)[1]
    text = SUPPORT_FAQ_TEXTS.get(topic, "Розділ не знайдено.")

    try:
        await callback.message.edit_text(text, reply_markup=support_inline_kb())
    except TelegramBadRequest:
        pass

    await callback.answer()


@router.message()
async def fallback_message(message: Message) -> None:
    """Обробляє будь-який невідомий текст, щоб бот не мовчав."""
    await message.answer(
        "🤔 Не зовсім зрозумів повідомлення.\n"
        "Скористайся кнопками меню нижче, напиши /help або звернися до менеджера в розділі «❓ FAQ / Підтримка» 👇",
        reply_markup=main_menu_kb(),
    )
