import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# Bot configuration
APP_NAME: str = "Kayo SMT Products Bot"
TOKEN: str = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("BOT_TOKEN environment variable not set!")

# Product categories and models
CATEGORIES = {
    "smt_pp": {
        "name": "🔧 SMT P&P Machine",
        "models": {
            "kayo_a4": {
                "name": "Kayo A4",
                "description": "Compact pick and place machine with high precision and speed. Ideal for small to medium production runs.",
                "link": "https://www.kayosmt.com/kayo-a4.html",
            },
            "kayo_a6l": {
                "name": "Kayo A6L",
                "description": "Advanced pick and place machine with enhanced placement speed and vision system. Suitable for diverse component sizes.",
                "link": "https://www.kayosmt.com/kayo-a6l.html",
            },
            "kayo_a8l": {
                "name": "Kayo A8L",
                "description": "High-end pick and place machine designed for large-scale production with maximum accuracy.",
                "link": "https://www.kayosmt.com/kayo-a8l.html",
            },
        },
    },
    "screen_printer": {
        "name": "🖨 Screen Printer",
        "models": {
            "kayo_p1000": {
                "name": "Kayo P1000",
                "description": "Semi-automatic screen printer with precise alignment and stable performance for SMT production lines.",
                "link": "https://www.kayosmt.com/kayo-p1000.html",
            },
            "kayo_5088": {
                "name": "Kayo 5088",
                "description": "High-precision screen printer with advanced features for professional PCB assembly.",
                "link": "https://www.kayosmt.com/kayo-5088.html",
            },
        },
    },
    "reflow_oven": {
        "name": "🔥 Reflow Oven",
        "models": {
            "reflow_a": {
                "name": "Reflow Oven A-Series",
                "description": "Efficient reflow soldering oven with precise temperature control for high-quality solder joints.",
                "link": "https://www.kayosmt.com/reflow-oven.html",
            },
        },
    },
    "wave_soldering": {
        "name": "🌊 Wave Soldering",
        "models": {
            "wave_a": {
                "name": "Wave Soldering Machine",
                "description": "Reliable wave soldering equipment for through-hole component assembly with excellent results.",
                "link": "https://www.kayosmt.com/wave-soldering.html",
            },
        },
    },
    "equipment": {
        "name": "⚙️ Equipment",
        "models": {
            "equipment_a": {
                "name": "SMT Equipment",
                "description": "Essential SMT production equipment and accessories for complete assembly lines.",
                "link": "https://www.kayosmt.com/equipment.html",
            },
        },
    },
    "aoi": {
        "name": "🔍 AOI",
        "models": {
            "aoi_a": {
                "name": "AOI Inspection System",
                "description": "Advanced Automated Optical Inspection system for detecting soldering defects and component placement errors.",
                "link": "https://www.kayosmt.com/aoi.html",
            },
        },
    },
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send welcome message with main menu."""
    keyboard = []
    for cat_key, cat_data in CATEGORIES.items():
        keyboard.append([InlineKeyboardButton(cat_data["name"], callback_data=f"cat_{cat_key}")])

    reply_markup = InlineKeyboardMarkup(keyboard)

    if update.message:
        await update.messa…
