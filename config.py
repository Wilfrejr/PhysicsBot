"""
Configuración del bot de Física.
"""

import os
from pathlib import Path

# ─── Intentar cargar .env automáticamente ────────────────────────
# Si existe un archivo .env en la carpeta del proyecto, lo carga
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
except ImportError:
    pass  # python-dotenv no está instalado, seguimos con variables de entorno

# ─── Token del Bot ───────────────────────────────────────────────
# Lee el token. Si no lo encuentra, usa el valor por defecto.
BOT_TOKEN = os.environ.get("BOT_TOKEN", "TU_TOKEN_AQUI")

# ─── Configuración general ───────────────────────────────────────
BOT_NAME = "PhysicsBot"
BOT_VERSION = "1.0.0"
BOT_AUTHOR = "Wilfredo V.R."

# Mensaje de bienvenida
WELCOME_MESSAGE = """
🌌 <b>¡Bienvenido a PhysicsBot!</b> 🌌

Soy tu asistente de física fundamental. Puedo ayudarte con:

🔹 <b>Constantes físicas</b> — Valores precisos de las constantes más importantes.
🔹 <b>Conversión de unidades</b> — Convierte entre cualquier sistema de unidades.

<b>Comandos disponibles:</b>
/start — Iniciar el bot
/help — Ver ayuda detallada
/constants — Listar constantes físicas
/constant &lt;nombre&gt; — Ver una constante específica
/convert — Conversor interactivo de unidades
/si &lt;valor&gt; &lt;unidad&gt; — Convertir a unidades SI
/about — Información del bot

¡Empecemos a explorar el universo! 🚀
"""

HELP_MESSAGE = """
📖 <b>Ayuda de PhysicsBot</b>

<b>🔬 Constantes Físicas</b>
• <code>/constants</code> — Muestra todas las constantes disponibles.
• <code>/constant c</code> — Muestra la velocidad de la luz.
• <code>/constant h</code> — Muestra la constante de Planck.

<b>🔄 Conversión de Unidades</b>
• <code>/convert</code> — Abre el menú interactivo de conversión.
• <code>/si 100 km/h</code> — Convierte 100 km/h a m/s.
• <code>/si 32 F</code> — Convierte 32 °F a Kelvin.

<b>Ejemplos de uso:</b>
<code>/constant G</code>
<code>/si 5.97e24 kg</code>
<code>/si 1 atm</code>

<b>Constantes disponibles:</b>
c, h, G, e, me, mp, k, NA, μ0, ε0, R, σ, α, ħ, λC
"""

ABOUT_MESSAGE = f"""
ℹ️ <b>Acerca de {BOT_NAME}</b>

Versión: <code>{BOT_VERSION}</code>
Autor: {BOT_AUTHOR}
Librería: python-telegram-bot (async)

Un proyecto de portfolio para demostrar:
• Manejo de APIs asíncronas.
• Arquitectura modular en Python.
• Conversión de unidades con precisión científica.
• Interfaz interactiva con botones inline.

📡 <a href=\"https://core.telegram.org/bots/api\">Telegram Bot API</a>
"""