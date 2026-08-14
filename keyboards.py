"""
Teclados inline (botones) para el bot de Física.
Permiten navegación interactiva por categorías de unidades.
"""

from telegram import InlineKeyboardButton, InlineKeyboardMarkup
from converters import CATEGORIES


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Menú principal del conversor."""
    keyboard = [
        [InlineKeyboardButton("📏 Longitud", callback_data="cat:length"),
         InlineKeyboardButton("⚖️ Masa", callback_data="cat:mass")],
        [InlineKeyboardButton("⏱️ Tiempo", callback_data="cat:time"),
         InlineKeyboardButton("🌡️ Temperatura", callback_data="cat:temp")],
        [InlineKeyboardButton("🚀 Velocidad", callback_data="cat:velocity"),
         InlineKeyboardButton("💨 Presión", callback_data="cat:pressure")],
        [InlineKeyboardButton("⚡ Energía", callback_data="cat:energy"),
         InlineKeyboardButton("💪 Fuerza", callback_data="cat:force")],
        [InlineKeyboardButton("🔌 Potencia", callback_data="cat:power"),
         InlineKeyboardButton("📐 Área", callback_data="cat:area")],
        [InlineKeyboardButton("🧪 Volumen", callback_data="cat:volume")],
    ]
    return InlineKeyboardMarkup(keyboard)


def category_keyboard(category_key: str) -> InlineKeyboardMarkup:
    """
    Genera un teclado con las unidades de una categoría.
    El usuario selecciona primero 'desde' y luego 'hacia'.
    """
    cat = CATEGORIES.get(category_key)
    if not cat:
        return InlineKeyboardMarkup([])

    buttons = []
    row = []
    for i, unit in enumerate(cat.units.keys()):
        row.append(InlineKeyboardButton(unit, callback_data=f"from:{category_key}:{unit}"))
        if (i + 1) % 3 == 0:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)

    buttons.append([InlineKeyboardButton("⬅️ Volver", callback_data="menu:main")])
    return InlineKeyboardMarkup(buttons)


def to_unit_keyboard(category_key: str, from_unit: str) -> InlineKeyboardMarkup:
    """
    Genera un teclado para seleccionar la unidad de destino,
    excluyendo la unidad de origen ya seleccionada.
    """
    cat = CATEGORIES.get(category_key)
    if not cat:
        return InlineKeyboardMarkup([])

    buttons = []
    row = []
    for i, unit in enumerate(cat.units.keys()):
        if unit == from_unit:
            continue
        row.append(InlineKeyboardButton(unit, callback_data=f"to:{category_key}:{from_unit}:{unit}"))
        if (i + 1) % 3 == 0:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)

    buttons.append([InlineKeyboardButton("⬅️ Volver", callback_data=f"cat:{category_key}")])
    return InlineKeyboardMarkup(buttons)


def temp_keyboard(step: str = "from") -> InlineKeyboardMarkup:
    """Teclado especial para temperatura (no está en CATEGORIES)."""
    units = ["C", "F", "K", "R"]
    buttons = []
    row = []
    for i, unit in enumerate(units):
        if step == "from":
            row.append(InlineKeyboardButton(f"°{unit}", callback_data=f"from:temp:{unit}"))
        else:
            # step == "to" con unidad origen ya seleccionada
            # El callback_data se construye en el handler
            pass
        if (i + 1) % 2 == 0:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    buttons.append([InlineKeyboardButton("⬅️ Volver", callback_data="menu:main")])
    return InlineKeyboardMarkup(buttons)


def temp_to_keyboard(from_unit: str) -> InlineKeyboardMarkup:
    """Teclado para seleccionar unidad destino en temperatura."""
    units = [u for u in ["C", "F", "K", "R"] if u != from_unit]
    buttons = []
    row = []
    for i, unit in enumerate(units):
        row.append(InlineKeyboardButton(f"°{unit}", callback_data=f"to:temp:{from_unit}:{unit}"))
        if (i + 1) % 2 == 0:
            buttons.append(row)
            row = []
    if row:
        buttons.append(row)
    buttons.append([InlineKeyboardButton("⬅️ Volver", callback_data="cat:temp")])
    return InlineKeyboardMarkup(buttons)