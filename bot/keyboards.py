from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from . import catalog
from .i18n import name, t

FB_LEVELS = ("low", "medium", "high")


def lang_pick_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[
        InlineKeyboardButton(text=t("uz", "btn_uz"), callback_data="lang:uz"),
        InlineKeyboardButton(text=t("ru", "btn_ru"), callback_data="lang:ru"),
    ]])


def choice_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, "btn_design"), callback_data="pick:design"),
         InlineKeyboardButton(text=t(lang, "btn_concept"), callback_data="pick:concept")],
        [InlineKeyboardButton(text=t(lang, "btn_feedback"), callback_data="pick:feedback")],
    ])


def level_kb(lang: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=t(lang, f"lvl_{k}"), callback_data=f"fb:{k}") for k in FB_LEVELS],
        [InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="pick:menu")],
    ])


def districts_kb(lang: str, only: list[int] | None = None) -> InlineKeyboardMarkup:
    """only: a staff member's districts (several set in the dashboard); None = every district (citizens)."""
    b = InlineKeyboardBuilder()
    for d in catalog.districts():
        if only is not None and d.num not in only:
            continue
        b.button(text=name(lang, d.name), callback_data=f"d:{d.num}")
    b.adjust(2)
    b.row(InlineKeyboardButton(text=t(lang, "btn_back"), callback_data="pick:menu"))  # to the main (or staff) menu
    return b.as_markup()


def streets_kb(d: catalog.Entry, lang: str, back: str = "back") -> InlineKeyboardMarkup:
    """back: "back" = to the district list; staff (one district only) go back to their menu ("pick:menu")."""
    b = InlineKeyboardBuilder()
    for s in catalog.streets(d):
        files = catalog.files(s)
        if files:
            mb = max(1, round(catalog.total_size(s) / 2**20))
            b.button(text=f"{name(lang, s.name)} · {mb} {t(lang, 'mb')}", callback_data=f"s:{d.num}:{s.num}")
    b.adjust(1)
    b.row(InlineKeyboardButton(text=t(lang, "btn_back"), callback_data=back))
    return b.as_markup()
