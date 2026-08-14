"""
Constantes físicas fundamentales.
Valores según CODATA 2018 (constantes de más alta precisión disponibles).
Todas las constantes se almacenan en unidades SI.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class PhysicalConstant:
    """Representa una constante física con su nombre, símbolo, valor y unidades."""
    name: str  # Nombre completo
    symbol: str  # Símbolo
    value: float  # Valor numérico
    units: str  # Unidades en SI
    description: str  # Breve descripción


# ─── Base de datos de constantes ─────────────────────────────────
CONSTANTS: Dict[str, PhysicalConstant] = {
    "c": PhysicalConstant(
        name="Velocidad de la luz en el vacío",
        symbol="c",
        value=299_792_458.0,
        units="m/s",
        description="Velocidad máxima a la que puede propagarse información en el universo."
    ),
    "h": PhysicalConstant(
        name="Constante de Planck",
        symbol="h",
        value=6.62607015e-34,
        units="J·s",
        description="Relaciona la energía de un fotón con su frecuencia."
    ),
    "ħ": PhysicalConstant(
        name="Constante de Planck reducida",
        symbol="ℏ",
        value=1.054571817e-34,
        units="J·s",
        description="h dividida por 2π. Usada en mecánica cuántica."
    ),
    "G": PhysicalConstant(
        name="Constante gravitacional de Newton",
        symbol="G",
        value=6.67430e-11,
        units="N·m²/kg²",
        description="Fuerza de atracción gravitatoria entre dos masas."
    ),
    "e": PhysicalConstant(
        name="Carga elemental",
        symbol="e",
        value=1.602176634e-19,
        units="C",
        description="Carga eléctrica de un protón (o valor absoluto de un electrón)."
    ),
    "me": PhysicalConstant(
        name="Masa del electrón",
        symbol="mₑ",
        value=9.1093837015e-31,
        units="kg",
        description="Masa en reposo del electrón."
    ),
    "mp": PhysicalConstant(
        name="Masa del protón",
        symbol="mₚ",
        value=1.67262192369e-27,
        units="kg",
        description="Masa en reposo del protón."
    ),
    "mn": PhysicalConstant(
        name="Masa del neutrón",
        symbol="mₙ",
        value=1.67492749804e-27,
        units="kg",
        description="Masa en reposo del neutrón."
    ),
    "k": PhysicalConstant(
        name="Constante de Boltzmann",
        symbol="k",
        value=1.380649e-23,
        units="J/K",
        description="Relaciona temperatura con energía térmica."
    ),
    "NA": PhysicalConstant(
        name="Número de Avogadro",
        symbol="Nₐ",
        value=6.02214076e23,
        units="mol⁻¹",
        description="Número de partículas en un mol de sustancia."
    ),
    "R": PhysicalConstant(
        name="Constante de los gases ideales",
        symbol="R",
        value=8.314462618,
        units="J/(mol·K)",
        description="Relaciona presión, volumen y temperatura de un gas ideal."
    ),
    "μ0": PhysicalConstant(
        name="Permeabilidad del vacío",
        symbol="μ₀",
        value=1.25663706212e-6,
        units="N/A² (H/m)",
        description="Capacidad del vacío para soportar campos magnéticos."
    ),
    "ε0": PhysicalConstant(
        name="Permisividad del vacío",
        symbol="ε₀",
        value=8.8541878128e-12,
        units="F/m",
        description="Capacidad del vacío para permitir campos eléctricos."
    ),
    "σ": PhysicalConstant(
        name="Constante de Stefan-Boltzmann",
        symbol="σ",
        value=5.670374419e-8,
        units="W/(m²·K⁴)",
        description="Relaciona la energía radiada por un cuerpo negro con su temperatura."
    ),
    "α": PhysicalConstant(
        name="Constante de estructura fina",
        symbol="α",
        value=7.2973525693e-3,
        units="adimensional",
        description="Mide la intensidad de la interacción electromagnética."
    ),
    "λC": PhysicalConstant(
        name="Longitud de onda de Compton",
        symbol="λc",
        value=2.42631023867e-12,
        units="m",
        description="Longitud de onda asociada a un fotón con la energía en reposo de un electrón."
    ),
    "g": PhysicalConstant(
        name="Aceleración de la gravedad (estándar)",
        symbol="g",
        value=9.80665,
        units="m/s²",
        description="Aceleración estándar de la gravedad en la superficie terrestre."
    ),
}


def format_scientific(value: float) -> str:
    """Formatea un número en notación científica legible."""
    if value == 0:
        return "0"
    abs_val = abs(value)
    if abs_val >= 1e6 or abs_val < 1e-3:
        return f"{value:.6e}"
    elif abs_val >= 1:
        return f"{value:,.6f}".rstrip("0").rstrip(".")
    else:
        return f"{value:.6f}".rstrip("0").rstrip(".")


def get_constant_message(key: str) -> str:
    """Genera el mensaje formateado para una constante."""
    key = key.strip().lower()
    # Mapeo de aliases
    aliases = {
        "planck": "h", "planck_reduced": "ħ", "hbar": "ħ",
        "gravitational": "G", "gravity": "G",
        "electron_charge": "e", "elementary_charge": "e",
        "electron_mass": "me", "proton_mass": "mp", "neutron_mass": "mn",
        "boltzmann": "k", "avogadro": "NA",
        "gas_constant": "R", "ideal_gas": "R",
        "permeability": "μ0", "permittivity": "ε0",
        "stefan_boltzmann": "σ", "fine_structure": "α",
        "compton": "λC", "gravity_earth": "g"
    }

    if key in aliases:
        key = aliases[key]

    const = CONSTANTS.get(key)
    if not const:
        available = ", ".join(f"<code>{k}</code>" for k in CONSTANTS.keys())
        return f"❌ Constante no encontrada.\n\n<b>Disponibles:</b> {available}"

    return f"""
🔬 <b>{const.name}</b>

<b>Símbolo:</b> {const.symbol}
<b>Valor:</b> <code>{format_scientific(const.value)}</code> {const.units}
<b>Descripción:</b> {const.description}
"""


def get_all_constants() -> str:
    """Genera la lista de todas las constantes."""
    lines = ["📋 <b>Constantes Físicas Fundamentales</b>\n"]
    for key, const in CONSTANTS.items():
        lines.append(f"<code>{key:>3}</code> → {const.symbol} = {format_scientific(const.value)} {const.units}")
    lines.append("\n💡 Usa <code>/constant &lt;nombre&gt;</code> para más detalles.")
    return "\n".join(lines)