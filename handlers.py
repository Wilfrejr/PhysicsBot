"""
Manejadores de comandos y callbacks del bot.
Aquí reside toda la lógica de interacción con el usuario.
"""

import logging
from telegram import Update
from telegram.ext import ContextTypes

from config import WELCOME_MESSAGE, HELP_MESSAGE, ABOUT_MESSAGE
from constants import get_constant_message, get_all_constants, CONSTANTS
from converters import (
    convert_any, convert_to_si, parse_input, get_units_list,
    CATEGORIES, convert_value
)
from keyboards import (
    main_menu_keyboard, category_keyboard, to_unit_keyboard,
    temp_keyboard, temp_to_keyboard
)

# Configurar logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ═══════════════════════════════════════════════════════════════
#  COMANDOS
# ═══════════════════════════════════════════════════════════════

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /start"""
    await update.message.reply_text(WELCOME_MESSAGE, parse_mode="HTML")


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /help"""
    await update.message.reply_text(HELP_MESSAGE, parse_mode="HTML")


async def constants_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /constants — lista todas las constantes."""
    text = get_all_constants()
    await update.message.reply_text(text, parse_mode="HTML")


async def constant_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /constant <nombre> — muestra una constante específica."""
    if not context.args:
        await update.message.reply_text(
            "⚠️ <b>Uso:</b> <code>/constant &lt;nombre&gt;</code>\n\n"
            "Ejemplo: <code>/constant c</code>\n\n"
            f"Constantes disponibles: <code>{', '.join(CONSTANTS.keys())}</code>",
            parse_mode="HTML"
        )
        return

    key = " ".join(context.args)
    text = get_constant_message(key)
    await update.message.reply_text(text, parse_mode="HTML")


async def convert_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /convert — abre el menú interactivo de conversión."""
    await update.message.reply_text(
        "🔄 <b>Conversor de Unidades</b>\n\n"
        "Selecciona una categoría para empezar:",
        parse_mode="HTML",
        reply_markup=main_menu_keyboard()
    )


async def si_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Maneja /si <valor> <unidad> — convierte a unidades SI.
    Ejemplo: /si 100 km/h
    """
    if not context.args:
        await update.message.reply_text(
            "⚠️ <b>Uso:</b> <code>/si &lt;valor&gt; &lt;unidad&gt;</code>\n\n"
            "Ejemplos:\n"
            "• <code>/si 100 km/h</code>\n"
            "• <code>/si 32 F</code>\n"
            "• <code>/si 1 atm</code>\n"
            "• <code>/si 5.97e24 kg</code>",
            parse_mode="HTML"
        )
        return

    # Unir todos los argumentos y parsear
    raw = " ".join(context.args)
    value, unit = parse_input(raw)

    if value is None or unit is None:
        await update.message.reply_text(
            "❌ No pude entender la entrada.\n\n"
            "Formato: <code>/si 100 km/h</code> o <code>/si 32 F</code>",
            parse_mode="HTML"
        )
        return

    result, si_unit, error = convert_to_si(value, unit)

    if error:
        await update.message.reply_text(error, parse_mode="HTML")
        return

    # Formatear el valor original
    from converters import _format_value as fmt
    await update.message.reply_text(
        f"✅ <b>Conversión a SI</b>\n\n"
        f"<code>{fmt(value)} {unit}</code> = <code>{fmt(result)} {si_unit}</code>",
        parse_mode="HTML"
    )


async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /about"""
    await update.message.reply_text(ABOUT_MESSAGE, parse_mode="HTML", disable_web_page_preview=True)


async def units_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja /units — lista todas las unidades disponibles."""
    text = get_units_list()
    await update.message.reply_text(text, parse_mode="HTML")


# ═══════════════════════════════════════════════════════════════
#  CALLBACKS (Botones Inline)
# ═══════════════════════════════════════════════════════════════

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja todos los callbacks de los botones inline."""
    query = update.callback_query
    await query.answer()  # Quitar el "reloj de carga" del botón

    data = query.data

    # ─── Menú principal ─────────────────────────────────────
    if data == "menu:main":
        await query.edit_message_text(
            "🔄 <b>Conversor de Unidades</b>\n\nSelecciona una categoría:",
            parse_mode="HTML",
            reply_markup=main_menu_keyboard()
        )
        return

    # ─── Seleccionar categoría ──────────────────────────────
    if data.startswith("cat:"):
        cat_key = data.split(":", 1)[1]

        if cat_key == "temp":
            await query.edit_message_text(
                "🌡️ <b>Temperatura</b>\n\nSelecciona la unidad de origen:",
                parse_mode="HTML",
                reply_markup=temp_keyboard("from")
            )
            return

        cat = CATEGORIES.get(cat_key)
        if cat:
            await query.edit_message_text(
                f"📐 <b>{cat.name}</b>\n\n"
                f"Unidad base SI: <code>{cat.base_unit}</code>\n\n"
                f"Selecciona la unidad de <b>origen</b>:",
                parse_mode="HTML",
                reply_markup=category_keyboard(cat_key)
            )
        return

    # ─── Seleccionar unidad de origen ───────────────────────
    if data.startswith("from:"):
        _, cat_key, from_unit = data.split(":", 2)

        if cat_key == "temp":
            await query.edit_message_text(
                f"🌡️ <b>Temperatura</b>\n\n"
                f"Origen: <code>°{from_unit}</code>\n\n"
                f"Selecciona la unidad de <b>destino</b>:",
                parse_mode="HTML",
                reply_markup=temp_to_keyboard(from_unit)
            )
            return

        cat = CATEGORIES.get(cat_key)
        if cat:
            await query.edit_message_text(
                f"📐 <b>{cat.name}</b>\n\n"
                f"Origen: <code>{from_unit}</code>\n\n"
                f"Selecciona la unidad de <b>destino</b>:",
                parse_mode="HTML",
                reply_markup=to_unit_keyboard(cat_key, from_unit)
            )
        return

    # ─── Seleccionar unidad de destino ──────────────────────
    if data.startswith("to:"):
        _, cat_key, from_unit, to_unit = data.split(":", 3)

        # Guardar en context.user_data para pedir el valor
        context.user_data["convert_state"] = {
            "category": cat_key,
            "from": from_unit,
            "to": to_unit,
        }

        unit_label = f"°{from_unit}" if cat_key == "temp" else from_unit
        unit_label_to = f"°{to_unit}" if cat_key == "temp" else to_unit

        await query.edit_message_text(
            f"✏️ <b>Conversión configurada</b>\n\n"
            f"{unit_label} → {unit_label_to}\n\n"
            f"Ahora envíame el <b>valor numérico</b> que quieres convertir.",
            parse_mode="HTML"
        )
        return


async def text_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """
    Maneja mensajes de texto normales.
    Si el usuario tiene un estado de conversión pendiente, procesa el valor.
    """
    text = update.message.text.strip()

    # Verificar si hay un estado de conversión pendiente
    state = context.user_data.get("convert_state")
    if state:
        try:
            value = float(text.replace(",", "."))
        except ValueError:
            await update.message.reply_text(
                "❌ Por favor envía solo un número. Ejemplo: <code>100</code> o <code>3.14e8</code>",
                parse_mode="HTML"
            )
            return

        cat_key = state["category"]
        from_unit = state["from"]
        to_unit = state["to"]

        # Limpiar el estado
        del context.user_data["convert_state"]

        # Realizar conversión
        if cat_key == "temp":
            from converters import convert_temperature
            result = convert_temperature(value, from_unit, to_unit)
            cat_name = "Temperatura"
        else:
            cat = CATEGORIES.get(cat_key)
            result = convert_value(value, from_unit, to_unit, cat)
            cat_name = cat.name

        from converters import _format_value as fmt
        unit_from = f"°{from_unit}" if cat_key == "temp" else from_unit
        unit_to = f"°{to_unit}" if cat_key == "temp" else to_unit

        await update.message.reply_text(
            f"✅ <b>Resultado ({cat_name})</b>\n\n"
            f"<code>{fmt(value)} {unit_from}</code> = <code>{fmt(result)} {unit_to}</code>\n\n"
            f"Usa <code>/convert</code> para otra conversión.",
            parse_mode="HTML"
        )
        return

    # Si no hay estado, interpretar como búsqueda de constante o conversión directa
    # Intentar parsear como "valor unidad"
    value, unit = parse_input(text)
    if value is not None and unit is not None:
        # Intentar convertir a SI automáticamente
        result, si_unit, error = convert_to_si(value, unit)
        if not error:
            from converters import _format_value as fmt
            await update.message.reply_text(
                f"✅ <b>Conversión automática a SI</b>\n\n"
                f"<code>{fmt(value)} {unit}</code> = <code>{fmt(result)} {si_unit}</code>\n\n"
                f"💡 Usa <code>/convert</code> para conversión entre unidades arbitrarias.",
                parse_mode="HTML"
            )
            return

    # Intentar buscar constante
    const_msg = get_constant_message(text)
    if "no encontrada" not in const_msg:
        await update.message.reply_text(const_msg, parse_mode="HTML")
        return

    # Mensaje por defecto
    await update.message.reply_text(
        "🤔 No entendí eso.\n\n"
        "Puedes:\n"
        "• Escribir <code>/constant c</code> para una constante\n"
        "• Escribir <code>/si 100 km/h</code> para convertir a SI\n"
        "• Usar <code>/convert</code> para el menú interactivo\n"
        "• Escribir un número con unidad (ej: <code>32 F</code>) para convertir automáticamente",
        parse_mode="HTML"
    )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Maneja errores del bot."""
    logger.error(f"Error: {context.error}", exc_info=True)
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "⚠️ Ocurrió un error inesperado. Por favor intenta de nuevo."
        )