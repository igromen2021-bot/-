from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import contacts_inline_kb, order_inline_kb

router = Router(name="orders")


@router.message(Command("order"))
@router.message(F.text == "🛒 Як замовити")
async def how_to_order(message: Message) -> None:
    await message.answer(
        "🛒 <b>Як оформити замовлення на чай:</b>\n\n"
        "1. Обери потрібні сорти в розділі <b>«🍵 Каталог чаю»</b>.\n"
        "2. Визначся з вагою: доступне фасування <b>50 г, 100 г або 250 г</b>.\n"
        "3. Напиши менеджеру назви чаїв, вагу та дані для доставки "
        "(ПІБ, номер телефону, місто та відділення).\n"
        "4. Отримай підтвердження й реквізити або обери оплату при отриманні.\n\n"
        "💡 <i>Мінімальне замовлення — від 200 грн. До кожного замовлення від 500 грн "
        "кладемо безкоштовний пробник нового сорту!</i>",
        reply_markup=order_inline_kb(),
    )


@router.message(Command("delivery"))
@router.message(F.text == "🚚 Доставка і оплата")
async def delivery_and_payment(message: Message) -> None:
    await message.answer(
        "🚚 <b>Доставка по Україні:</b>\n"
        "• <b>Нова Пошта</b> — у відділення, поштомат або кур'єром (1–2 дні).\n"
        "• <b>Укрпошта</b> — стандарт або експрес (2–4 дні).\n"
        "• <b>Самовивіз</b> — з нашої крамниці за попереднім підтвердженням.\n"
        "• <b>Безкоштовна доставка</b> на замовлення від <b>1000 грн</b>.\n\n"
        "⏱️ <b>Графік відправок:</b>\n"
        "Замовлення, підтверджені до <b>16:00</b>, їдуть у той самий день (Пн–Сб).\n\n"
        "💳 <b>Способи оплати:</b>\n"
        "• Онлайн-оплата карткою / Apple Pay / Google Pay.\n"
        "• Переказ на реквізити ФОП (IBAN).\n"
        "• Післяплата у відділенні Нової Пошти (комісія перевізника за тарифом НП).",
    )


@router.message(Command("contacts"))
@router.message(F.text == "📞 Контакти")
async def shop_contacts(message: Message) -> None:
    await message.answer(
        "📞 <b>Контакти TeaHouse:</b>\n\n"
        "• <b>Графік підтримки:</b> Пн–Сб, 09:00–20:00 (Нд — вихідний)\n"
        "• <b>Телефон:</b> <code>+38 (067) 000-00-00</code>\n"
        "• <b>Email:</b> <code>support@teahouse.example.com</code>\n"
        "• <b>Опт та кав'ярні:</b> пиши менеджеру з поміткою <code>ОПТ</code>\n\n"
        "Обирай зручний спосіб зв'язку нижче 👇",
        reply_markup=contacts_inline_kb(),
    )
