"""
Motor de conversión de unidades.
Soporta múltiples categorías: longitud, masa, tiempo, temperatura, velocidad,
presión, energía y fuerza.
"""

from typing import Dict, Callable, Tuple, Optional
from dataclasses import dataclass
import re


@dataclass
class UnitCategory:
    """Define una categoría de unidades con su unidad base (SI)."""
    name: str
    base_unit: str
    units: Dict[str, float]  # factor de conversión a la unidad base
    special: bool = False  # True si requiere conversión especial (ej.: temperatura)


# ─── Definición de categorías de unidades ────────────────────────

# Longitud (base: metro)
LENGTH = UnitCategory(
    name="Longitud",
    base_unit="m",
    units={
        "m": 1.0,
        "km": 1000.0,
        "cm": 0.01,
        "mm": 0.001,
        "μm": 1e-6,
        "nm": 1e-9,
        "mi": 1609.344,
        "yd": 0.9144,
        "ft": 0.3048,
        "in": 0.0254,
        "nmi": 1852.0,  # milla náutica
        "ly": 9.461e15,  # año luz (approx.)
        "au": 1.496e11,  # unidad astronómica
    }
)

# Masa (base: kilogramo)
MASS = UnitCategory(
    name="Masa",
    base_unit="kg",
    units={
        "kg": 1.0,
        "g": 0.001,
        "mg": 1e-6,
        "t": 1000.0,  # tonelada métrica
        "lb": 0.45359237,
        "oz": 0.0283495,
        "slug": 14.5939,
        "u": 1.66053906660e-27,  # unidad de masa atómica
    }
)

# Tiempo (base: segundo)
TIME = UnitCategory(
    name="Tiempo",
    base_unit="s",
    units={
        "s": 1.0,
        "min": 60.0,
        "h": 3600.0,
        "d": 86400.0,
        "wk": 604800.0,
        "y": 31536000.0,  # año (365 días)
        "ms": 0.001,
        "μs": 1e-6,
        "ns": 1e-9,
    }
)

# Velocidad (base: m/s)
# Se construye a partir de longitud/tiempo, pero incluimos unidades compuestas
VELOCITY = UnitCategory(
    name="Velocidad",
    base_unit="m/s",
    units={
        "m/s": 1.0,
        "km/h": 1000.0 / 3600.0,
        "mph": 1609.344 / 3600.0,
        "kn": 1852.0 / 3600.0,  # nudo
        "ft/s": 0.3048,
        "c": 299_792_458.0,  # velocidad de la luz
    }
)

# Presión (base: pascal)
PRESSURE = UnitCategory(
    name="Presión",
    base_unit="Pa",
    units={
        "Pa": 1.0,
        "kPa": 1000.0,
        "MPa": 1e6,
        "GPa": 1e9,
        "bar": 1e5,
        "mbar": 100.0,
        "atm": 101325.0,
        "psi": 6894.757,
        "mmHg": 133.322,
        "Torr": 133.322,
        "inHg": 3386.39,
    }
)

# Energía (base: Joule)
ENERGY = UnitCategory(
    name="Energía",
    base_unit="J",
    units={
        "J": 1.0,
        "kJ": 1000.0,
        "MJ": 1e6,
        "GJ": 1e9,
        "cal": 4.184,
        "kcal": 4184.0,
        "eV": 1.602176634e-19,
        "keV": 1.602176634e-16,
        "MeV": 1.602176634e-13,
        "GeV": 1.602176634e-10,
        "Wh": 3600.0,
        "kWh": 3.6e6,
        "MWh": 3.6e9,
        "BTU": 1055.06,
    }
)

# Fuerza (base: newton)
FORCE = UnitCategory(
    name="Fuerza",
    base_unit="N",
    units={
        "N": 1.0,
        "kN": 1000.0,
        "MN": 1e6,
        "dyn": 1e-5,
        "lbf": 4.44822,
        "kgf": 9.80665,
        "pdl": 0.138255,
    }
)

# Potencia (base: vatio)
POWER = UnitCategory(
    name="Potencia",
    base_unit="W",
    units={
        "W": 1.0,
        "kW": 1000.0,
        "MW": 1e6,
        "GW": 1e9,
        "hp": 745.7,  # caballo de fuerza (mecánico)
        "PS": 735.5,  # caballo de vapor (métrico)
    }
)

# Área (base: m²)
AREA = UnitCategory(
    name="Área",
    base_unit="m²",
    units={
        "m²": 1.0,
        "km²": 1e6,
        "cm²": 1e-4,
        "mm²": 1e-6,
        "ha": 1e4,  # hectárea
        "acre": 4046.86,
        "ft²": 0.092903,
        "in²": 0.00064516,
    }
)

# Volumen (base: m³)
VOLUME = UnitCategory(
    name="Volumen",
    base_unit="m³",
    units={
        "m³": 1.0,
        "L": 0.001,
        "mL": 1e-6,
        "cm³": 1e-6,
        "ft³": 0.0283168,
        "gal": 0.00378541,  # galón US
        "qt": 0.000946353,  # cuarto US
        "pt": 0.000473176,  # pinta US
        "fl oz": 2.95735e-5,  # onza líquida US
    }
)

# Todas las categorías
CATEGORIES: Dict[str, UnitCategory] = {
    "length": LENGTH,
    "mass": MASS,
    "time": TIME,
    "velocity": VELOCITY,
    "pressure": PRESSURE,
    "energy": ENERGY,
    "force": FORCE,
    "power": POWER,
    "area": AREA,
    "volume": VOLUME,
}


def _format_value(value: float) -> str:
    """Formatea un valor numérico de forma elegante."""
    if value == 0:
        return "0"
    abs_val = abs(value)
    if abs_val >= 1e6 or (1e-3 > abs_val > 0):
        return f"{value:.6e}"
    elif abs_val >= 1:
        s = f"{value:,.6f}"
        s = s.rstrip("0").rstrip(".")
        return s
    else:
        s = f"{value:.6f}"
        s = s.rstrip("0").rstrip(".")
        return s if s else "0"


def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Conversión especial para temperaturas."""
    # Primero convertir a Kelvin
    if from_unit == "C":
        kelvin = value + 273.15
    elif from_unit == "F":
        kelvin = (value - 32) * 5 / 9 + 273.15
    elif from_unit == "K":
        kelvin = value
    elif from_unit == "R":
        kelvin = value * 5 / 9
    else:
        raise ValueError(f"Unidad de temperatura desconocida: {from_unit}")

    # Luego convertir de Kelvin a destino
    if to_unit == "C":
        return kelvin - 273.15
    elif to_unit == "F":
        return (kelvin - 273.15) * 9 / 5 + 32
    elif to_unit == "K":
        return kelvin
    elif to_unit == "R":
        return kelvin * 9 / 5
    else:
        raise ValueError(f"Unidad de temperatura desconocida: {to_unit}")


def convert_value(value: float, from_unit: str, to_unit: str, category: UnitCategory) -> float:
    """Convierte un valor entre dos unidades de una categoría."""
    from_unit = from_unit.strip()
    to_unit = to_unit.strip()

    if from_unit == to_unit:
        return value

    # Temperatura es especial
    if category.name == "Temperatura":
        return convert_temperature(value, from_unit, to_unit)

    # Conversión normal: multiplicar por factor origen, dividir por factor destino
    if from_unit not in category.units:
        raise ValueError(f"Unidad origen no soportada: '{from_unit}'")
    if to_unit not in category.units:
        raise ValueError(f"Unidad destino no soportada: '{to_unit}'")

    base_value = value * category.units[from_unit]
    return base_value / category.units[to_unit]


def find_category(unit: str) -> Optional[UnitCategory]:
    """Encuentra a qué categoría pertenece una unidad."""
    unit = unit.strip()
    for cat in CATEGORIES.values():
        if unit in cat.units:
            return cat
    return None


def convert_any(value: float, from_unit: str, to_unit: str) -> Tuple[float, str, str, str]:
    """
    Convierte entre cualquier par de unidades conocidas.
    Retorna: (valor_resultado, unidad_destino, categoría, mensaje_error)
    """
    from_cat = find_category(from_unit)
    to_cat = find_category(to_unit)

    if from_cat is None:
        return 0, "", "", f"❌ No reconozco la unidad '{from_unit}'."
    if to_cat is None:
        return 0, "", "", f"❌ No reconozco la unidad '{to_unit}'."
    if from_cat != to_cat:
        return 0, "", "", f"❌ No puedo convertir entre '{from_unit}' ({from_cat.name}) y '{to_unit}' ({to_cat.name})."

    try:
        result = convert_value(value, from_unit, to_unit, from_cat)
        return result, to_unit, from_cat.name, ""
    except ValueError as e:
        return 0, "", "", str(e)


def convert_to_si(value: float, unit: str) -> Tuple[float, str, str]:
    """
    Convierte un valor a su unidad base SI.
    Retorna: (valor_si, unidad_si, mensaje)
    """
    unit = unit.strip()

    # Temperatura especial
    if unit in ("C", "F", "K", "R"):
        result = convert_temperature(value, unit, "K")
        return result, "K", ""

    cat = find_category(unit)
    if cat is None:
        # Intentar detectar temperatura con símbolo de grado
        clean = unit.replace("°", "").replace("º", "").strip()
        if clean in ("C", "F"):
            return convert_to_si(value, clean)
        return 0, "", f"❌ No reconozco la unidad '{unit}'."

    try:
        result = convert_value(value, unit, cat.base_unit, cat)
        return result, cat.base_unit, ""
    except ValueError as e:
        return 0, "", str(e)


def parse_input(text: str) -> Tuple[Optional[float], Optional[str]]:
    """
    Parsea una entrada del tipo '100 km/h' o '5.97e24 kg'.
    Retorna: (valor, unidad) o (None, None) si falla.
    """
    text = text.strip()
    # Permite que el número y la unidad estén separados o no por espacios
    match = re.match(r'^([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)\s*(.+)$', text)
    if not match:
        return None, None
    try:
        value = float(match.group(1))
        unit = match.group(2).strip()
        return value, unit
    except ValueError:
        return None, None


def get_units_list() -> str:
    """Genera una lista formateada de todas las unidades disponibles."""
    lines = ["📏 <b>Unidades disponibles por categoría</b>\n"]
    for key, cat in CATEGORIES.items():
        units_str = ", ".join(f"<code>{u}</code>" for u in cat.units.keys())
        lines.append(f"<b>{cat.name}</b> ({cat.base_unit}): {units_str}")
    lines.append("\n🌡️ <b>Temperatura</b>: <code>C</code>, <code>F</code>, <code>K</code>, <code>R</code>")
    return "\n".join(lines)