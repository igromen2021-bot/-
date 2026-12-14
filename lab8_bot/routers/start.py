from html import escape

from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from keyboards import main_menu_kb

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    user_name = escape(message.from_user.first_name) if message.from_user else "друже"
    await message.answer(
        f"👋 Привіт, <b>{user_name}</b>!\n\n"
        "Це бот підтримки покупки чаю крамниці <b>TeaHouse</b> 🍵\n\n"
        "Тут можна переглянути каталог сортів, підібрати чай під свій смак, "
        "дізнатися умови доставки й оплати, а також отримати швидку допомогу "
        "щодо замовлення.\n\n"
        "Обери потрібний розділ у меню нижче 👇",
        reply_markup=main_menu_kb(),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "📌 <b>Доступні команди:</b>\n"
        "/start — головне меню\n"
        "/help — список команд\n"
        "/catalog — каталог сортів чаю\n"
        "/order — як оформити замовлення\n"
        "/delivery — доставка та оплата\n"
        "/tips — поради з вибору та заварювання\n"
        "/support — FAQ та підтримка покупців\n"
        "/contacts — контакти крамниці\n\n"
        "Або просто користуйся кнопками внизу 👇",
        reply_markup=main_menu_kb(),
    )
