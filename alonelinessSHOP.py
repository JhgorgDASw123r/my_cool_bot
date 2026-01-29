import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.types.input_file import FSInputFile


# ==================================================
# CONFIG — ВСТАВЬ СЮДА НОВЫЙ ТОКЕН
# ==================================================
BOT_TOKEN = "8216710074:AAGfP-zwjLEwoJWrCVXXvUwE3jSKpGiWqck"


# ==================================================
# BOT INIT (aiogram 3.7+)
# ==================================================
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher()


# ==================================================
# PATHS (папка assets рядом с файлом)
# ==================================================
IMG_START = "assets/start.jpg"
IMG_SIGN  = "assets/sign.jpg"
IMG_MERCH = "assets/merch.jpg"

VID_VIDEO_HI = "assets/video_hi.mp4"
VID_TATTOO   = "assets/tattoo.mp4"


# ==================================================
# KEYBOARDS
# ==================================================
def kb_main():
    kb = InlineKeyboardBuilder()

    kb.button(text="✍️ Роспись", callback_data="menu:sign")
    kb.button(text="🎥 Видео Hi", callback_data="menu:video")
    kb.button(text="👕 Мерч", callback_data="menu:merch")
    kb.button(text="🖤 Татуировка", callback_data="menu:tattoo")
    kb.button(text="🌐 Перейти на сайт", url="https://aloneliness.ru")

    kb.adjust(2, 2, 1)
    return kb.as_markup()


def kb_back():
    kb = InlineKeyboardBuilder()
    kb.button(text="⬅️ Назад", callback_data="menu:back")
    return kb.as_markup()


def kb_pay_sign():
    kb = InlineKeyboardBuilder()
    kb.button(text="💳 Оплатить", url="https://t.me/tribute/app?startapp=dEGL")
    kb.button(text="⬅️ Назад", callback_data="menu:back")
    kb.adjust(1, 1)
    return kb.as_markup()


def kb_pay_video():
    kb = InlineKeyboardBuilder()
    kb.button(text="💳 Оплатить", url="https://t.me/tribute/app?startapp=dEGY")
    kb.button(text="⬅️ Назад", callback_data="menu:back")
    kb.adjust(1, 1)
    return kb.as_markup()


# ==================================================
# TEXTS
# ==================================================
START_TEXT = (
    "Привет! 👋\n\n"
    "Это бот для оплаты товаров с моего сайта 🖤\n"
    "Тут ты без проблем сможешь быстро оплатить заказ 💸\n"
    "и связаться с поддержкой, если возникнут вопросы 🛟\n\n"
    "Удачи в выборе 🙂"
)

SIGN_TEXT = (
    "<b>Роспись (фото с вашим текстом/стиме)</b>\n\n"
    "Заявки с текстом рассматриваются отдельно и если ваш текст я посчитаю странным — "
    "то вам будет отправлено фото только с вашим юзернеймом.\n\n"
    "<blockquote><b>ВАЖНО</b>\n"
    "В комментариях укажите свой телеграм юз.\n"
    "Если вы отправите анонимно, я не смогу найти отправителя.</blockquote>\n\n"
    "Сумма: <b>899 ₽</b> ✍️"
)

VIDEO_TEXT = (
    "<b>Видео Hi</b>\n\n"
    "Короткое видео-приветствие специально для тебя 🎥🙂\n\n"
    "<blockquote><b>ВАЖНО</b>\n"
    "В комментариях укажите свой телеграм юз.\n"
    "Если вы отправите анонимно, я не смогу найти отправителя.</blockquote>\n\n"
    "Сумма: <b>1999 ₽</b> 🎬"
)

MERCH_TEXT = (
    "Мне лень было делать эту кнопку 😅\n\n"
    "Так что по поводу одежды напиши саппорту:\n"
    "<b>@alonelinessHELP</b> 👕"
)

TATTOO_TEXT = (
    "Данный товар строго <b>18+</b> 🔞\n\n"
    "Если вы проживаете в Москве 🏙️\n"
    "и хотите татуировку, набитую артистом —\n"
    "напишите саппорту:\n"
    "<b>@alonelinessHELP</b> 🖤"
)


# ==================================================
# HELPERS
# ==================================================
async def safe_delete(msg: Message):
    try:
        await msg.delete()
    except Exception:
        pass


async def send_photo(chat_id: int, path: str, text: str, kb=None):
    try:
        await bot.send_photo(chat_id, FSInputFile(path), caption=text, reply_markup=kb)
    except Exception:
        await bot.send_message(chat_id, text, reply_markup=kb)


async def send_video(chat_id: int, path: str, text: str, kb=None):
    try:
        await bot.send_video(chat_id, FSInputFile(path), caption=text, reply_markup=kb)
    except Exception:
        await bot.send_message(chat_id, text, reply_markup=kb)


# ==================================================
# HANDLERS
# ==================================================
@dp.message(CommandStart())
async def start(message: Message):
    await send_photo(message.chat.id, IMG_START, START_TEXT, kb_main())


@dp.callback_query(F.data == "menu:back")
async def back(callback: CallbackQuery):
    await safe_delete(callback.message)
    await send_photo(callback.from_user.id, IMG_START, START_TEXT, kb_main())
    await callback.answer()


@dp.callback_query(F.data == "menu:sign")
async def sign(callback: CallbackQuery):
    await safe_delete(callback.message)
    await send_photo(callback.from_user.id, IMG_SIGN, SIGN_TEXT, kb_pay_sign())
    await callback.answer()


@dp.callback_query(F.data == "menu:video")
async def video(callback: CallbackQuery):
    await safe_delete(callback.message)
    await send_video(callback.from_user.id, VID_VIDEO_HI, VIDEO_TEXT, kb_pay_video())
    await callback.answer()


@dp.callback_query(F.data == "menu:merch")
async def merch(callback: CallbackQuery):
    await safe_delete(callback.message)
    await send_photo(callback.from_user.id, IMG_MERCH, MERCH_TEXT, kb_back())
    await callback.answer()


@dp.callback_query(F.data == "menu:tattoo")
async def tattoo(callback: CallbackQuery):
    await safe_delete(callback.message)
    await send_video(callback.from_user.id, VID_TATTOO, TATTOO_TEXT, kb_back())
    await callback.answer()


# ==================================================
# RUN
# ==================================================
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
