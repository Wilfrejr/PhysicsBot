"""
PhysicsBot — Bot de Telegram para constantes físicas y conversión de unidades.

Punto de entrada principal del bot.
Usa python-telegram-bot v20+ (asyncio).

Uso:
    python bot.py

Requiere:
    - Variable de entorno BOT_TOKEN con el token del bot de Telegram.
    - O modificar config.py para poner el token directamente (no recomendado).
"""

import os
import sys
import logging

from telegram import BotCommand, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
)

from config import BOT_TOKEN, BOT_NAME
from handlers import (
    start_command,
    help_command,
    constants_command,
    constant_command,
    convert_command,
    si_command,
    about_command,
    units_command,
    button_callback,
    text_message_handler,
    error_handler,
)

# ─── Logging ─────────────────────────────────────────────────────
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ─── Comandos del bot (menú de Telegram) ─────────────────────────
async def post_init(application: Application) -> None:
    """Configura los comandos del bot que aparecen en el menú de Telegram."""
    commands = [
        BotCommand("start", "Iniciar el bot"),
        BotCommand("help", "Ayuda y ejemplos"),
        BotCommand("constants", "Lista de constantes físicas"),
        BotCommand("constant", "Ver una constante específica"),
        BotCommand("convert", "Conversor interactivo"),
        BotCommand("si", "Convertir a unidades SI"),
        BotCommand("units", "Lista de unidades disponibles"),
        BotCommand("about", "Acerca del bot"),
    ]
    await application.bot.set_my_commands(commands)
    logger.info(f"✅ {BOT_NAME} iniciado correctamente.")


# ─── Main ────────────────────────────────────────────────────────
def main() -> None:
    """Inicia el bot."""
    # Verificar token
    token = BOT_TOKEN
    if token == "BOT_TOKEN" or not token:
        logger.error("❌ BOT_TOKEN no configurado. Define la variable de entorno BOT_TOKEN.")
        logger.error("   Ejemplo: export BOT_TOKEN='123456:ABC-DEF...'")
        sys.exit(1)

    # Crear la aplicación (async)
    application = (
        Application.builder()
        .token(token)
        .post_init(post_init)
        .build()
    )

    # ─── Registrar handlers ─────────────────────────────────────

    # Comandos
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("constants", constants_command))
    application.add_handler(CommandHandler("constant", constant_command))
    application.add_handler(CommandHandler("convert", convert_command))
    application.add_handler(CommandHandler("si", si_command))
    application.add_handler(CommandHandler("about", about_command))
    application.add_handler(CommandHandler("units", units_command))

    # Callbacks de botones inline
    application.add_handler(CallbackQueryHandler(button_callback))

    # Mensajes de texto (fallback)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_message_handler))

    # Manejador de errores
    application.add_error_handler(error_handler)

    # ─── Iniciar polling ────────────────────────────────────────
    logger.info("🚀 Iniciando polling...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()