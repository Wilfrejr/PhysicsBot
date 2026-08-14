# 🌌 PhysicsBot

> Bot de Telegram para consultar **constantes físicas fundamentales** y realizar **conversiones de unidades** con precisión científica.

Un proyecto de portfolio construido con **Python** y la librería **python-telegram-bot** (v20+, async), diseñado para demostrar buenas prácticas de arquitectura modular, manejo de APIs asíncronas y desarrollo de interfaces conversacionales interactivas.

---

## 🚀 Características

| Característica | Descripción |
|----------------|-------------|
| 🔬 **Constantes físicas** | 17 constantes fundamentales con valores CODATA 2018 |
| 🔄 **Conversor interactivo** | Menús inline con botones para navegar categorías y unidades |
| 📐 **Múltiples categorías** | Longitud, masa, tiempo, temperatura, velocidad, presión, energía, fuerza, potencia, área, volumen |
| ⚡ **Conversión directa a SI** | Comando `/si` para convertir cualquier valor a unidades base del SI |
| 🌡️ **Temperatura inteligente** | Soporta °C, °F, K y °R con conversión exacta |
| 🤖 **Respuesta automática** | Si escribes un número con unidad, el bot intenta convertirlo a SI |
| 📱 **Menú de comandos** | Comandos visibles en el menú de Telegram |

---

## 📁 Estructura del Proyecto

```
physics_bot/
├── bot.py              # Punto de entrada: configura y ejecuta el bot
├── config.py           # Configuración, mensajes y token
├── constants.py        # Base de datos de constantes físicas (CODATA 2018)
├── converters.py       # Motor de conversión de unidades
├── handlers.py         # Lógica de comandos y callbacks
├── keyboards.py        # Teclados inline (botones interactivos)
├── requirements.txt    # Dependencias
├── .env.example        # Plantilla para variables de entorno
└── README.md           # Este archivo
```

### Arquitectura

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Telegram  │────▶│   bot.py    │────▶│  handlers   │
│    API      │◀────│  (asyncio)  │◀────│  (lógica)   │
└─────────────┘     └─────────────┘     └──────┬──────┘
                                                │
                       ┌────────────────────────┼────────────────────────┐
                       ▼                        ▼                        ▼
                 ┌──────────┐           ┌──────────┐           ┌──────────┐
                 │ constants│           │converters│           │ keyboards│
                 │  (datos) │           │ (motor)  │           │  (UI)    │
                 └──────────┘           └──────────┘           └──────────┘
```

---

## 🛠️ Instalación

### 1. Clonar o descargar el proyecto

```bash
cd physics_bot
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# Linux/macOS
source venv/bin/activate

# Windows
venv\\Scripts\\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar el token

Obtén un token hablando con [@BotFather](https://t.me/BotFather) en Telegram.

**Opción A — Variable de entorno (recomendada):**
```bash
export BOT_TOKEN="123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"
```

**Opción B — Archivo .env:**
```bash
cp .env.example .env
# Edita .env y pega tu token
```

### 5. Ejecutar

```bash
python bot.py
```

Deberías ver:
```
✅ PhysicsBot iniciado correctamente.
🚀 Iniciando polling...
```

---

## 📖 Comandos

| Comando | Descripción | Ejemplo |
|---------|-------------|---------|
| `/start` | Inicia el bot y muestra bienvenida | `/start` |
| `/help` | Muestra ayuda detallada | `/help` |
| `/constants` | Lista todas las constantes | `/constants` |
| `/constant` | Muestra una constante específica | `/constant c` |
| `/convert` | Abre el conversor interactivo | `/convert` |
| `/si` | Convierte un valor a unidades SI | `/si 100 km/h` |
| `/units` | Lista todas las unidades soportadas | `/units` |
| `/about` | Información del bot | `/about` |

---

## 🔬 Constantes incluidas

| Clave | Nombre | Valor (SI) |
|-------|--------|-----------|
| `c` | Velocidad de la luz | 299,792,458 m/s |
| `h` | Constante de Planck | 6.626×10⁻³⁴ J·s |
| `ħ` | Planck reducida | 1.055×10⁻³⁴ J·s |
| `G` | Gravitacional de Newton | 6.674×10⁻¹¹ N·m²/kg² |
| `e` | Carga elemental | 1.602×10⁻¹⁹ C |
| `me` | Masa del electrón | 9.109×10⁻³¹ kg |
| `mp` | Masa del protón | 1.673×10⁻²⁷ kg |
| `mn` | Masa del neutrón | 1.675×10⁻²⁷ kg |
| `k` | Boltzmann | 1.381×10⁻²³ J/K |
| `NA` | Avogadro | 6.022×10²³ mol⁻¹ |
| `R` | Gases ideales | 8.314 J/(mol·K) |
| `μ0` | Permeabilidad del vacío | 1.257×10⁻⁶ H/m |
| `ε0` | Permisividad del vacío | 8.854×10⁻¹² F/m |
| `σ` | Stefan-Boltzmann | 5.670×10⁻⁸ W/(m²·K⁴) |
| `α` | Estructura fina | 7.297×10⁻³ |
| `λC` | Longitud de Compton | 2.426×10⁻¹² m |
| `g` | Gravedad terrestre | 9.807 m/s² |

---

## 🔄 Unidades soportadas

### Longitud
`m`, `km`, `cm`, `mm`, `μm`, `nm`, `mi`, `yd`, `ft`, `in`, `nmi`, `ly`, `au`

### Masa
`kg`, `g`, `mg`, `t`, `lb`, `oz`, `slug`, `u`

### Tiempo
`s`, `min`, `h`, `d`, `wk`, `y`, `ms`, `μs`, `ns`

### Velocidad
`m/s`, `km/h`, `mph`, `kn`, `ft/s`, `c`

### Presión
`Pa`, `kPa`, `MPa`, `GPa`, `bar`, `mbar`, `atm`, `psi`, `mmHg`, `Torr`, `inHg`

### Energía
`J`, `kJ`, `MJ`, `GJ`, `cal`, `kcal`, `eV`, `keV`, `MeV`, `GeV`, `Wh`, `kWh`, `MWh`, `BTU`

### Fuerza
`N`, `kN`, `MN`, `dyn`, `lbf`, `kgf`, `pdl`

### Potencia
`W`, `kW`, `MW`, `GW`, `hp`, `PS`

### Temperatura
`C`, `F`, `K`, `R`

---

## 💡 Aprendizajes clave

Este proyecto te enseña:

1. **Asyncio en Python** — El bot usa `async`/`await` para manejar múltiples usuarios simultáneamente sin bloqueos.
2. **Arquitectura modular** — Cada responsabilidad está separada: config, datos, lógica, UI.
3. **Patrón de estados con `user_data`** — El conversor interactivo guarda el estado de la conversación en memoria por usuario.
4. **Callbacks inline** — Los botones de Telegram usan `callback_data` para comunicar acciones al servidor.
5. **Notación científica** — Formateo inteligente de números grandes/pequeños con notación exponencial.

---

## 📝 Licencia

MIT — Libre para usar, modificar y distribuir.

---

> 🚀 *"La física no es algo que suceda en un laboratorio, es la forma en que funciona el universo."*