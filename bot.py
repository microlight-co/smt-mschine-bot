import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


CATEGORIES = {
    "smt_pp": {
        "title": "🏭 SMT P&P Machine",
        "products": [
            {
                "id": "kayo_a4",
                "name": "KAYO A4",
                "description": (
                    "دستگاه Pick & Place دسکتاپ با ۴ هد حرارتی\n\n"
                    "✅ مناسب برای کارگاه‌های کوچک و مونتاژ PCB\n"
                    "✅ سرعت بالا با دقت فوق‌العاده\n"
                    "✅ کاربری آسان و مناسب برای مبتدی‌ها"
                ),
                "link": "https://kayosmt.ir/product/desktop-4-heads-kayo-a4/",
            },
            {
                "id": "kayo_a6l",
                "name": "KAYO A6L",
                "description": (
                    "دستگاه Pick & Place با ۶ هد\n\n"
                    "✅ مناسب برای خطوط تولید نیمه‌صنعتی\n"
                    "✅ سرعت و دقت بالا با قابلیت ۳ بعدی\n"
                    "✅ عملکرد پایدار در تولید مداوم"
                ),
                "link": "https://kayosmt.ir/product/6-heads-kayo-1706-3dsg/",
            },
            {
                "id": "kayo_a8l",
                "name": "KAYO A8L",
                "description": (
                    "دستگاه Pick & Place حرفه‌ای با ۸ هد\n\n"
                    "✅ مناسب برای خطوط تولید صنعتی\n"
                    "✅ حداکثر سرعت و دقت در مونتاژ PCB\n"
                    "✅ بهترین انتخاب برای تولید انبوه"
                ),
                "link": "https://kayosmt.ir/product/8-heads-kayo-a8l/",
            },
        ],
    },
    "screen_printer": {
        "title": "🖨 Screen Printer",
        "products": [
            {
                "id": "kayo_p1000",
                "name": "KAYO P1000",
                "description": (
                    "دستگاه چاپ صفحه (Screen Printer) دستی\n\n"
                    "✅ مناسب برای کارگاه‌های کوچک\n"
                    "✅ کاربری آسان با دقت بالا\n"
                    "✅ قیمت مناسب برای شروع کار"
                ),
                "link": "https://kayosmt.ir/product/manual-kayo-p1000/",
            },
            {
                "id": "kayo_5088",
                "name": "KAYO 5088",
                "description": (
                    "دستگاه چاپ صفحه نیمه‌اتوماتیک\n\n"
                    "✅ مناسب برای خطوط تولید متوسط\n"
                    "✅ دقت و سرعت بالا با تنظیمات دقیق\n"
                    "✅ کاهش خطای انسانی در چاپ"
                ),
                "link": "https://kayosmt.ir/product/semi-automatic-kayo-5088/",
            },
        ],
    },
}


def build_main_menu():
    keyboard = []
    for cat_id, cat_data in CATEGORIES.items():
        keyboard.append(
            [InlineKeyboardButton(cat_data["title"], callback_data=f"cat:{cat_id}")]
        )
    keyboard.append(
        [InlineKeyboardButton("📞 تماس با ما", url="https://kayosmt.ir/contact/")]
    )
    return InlineKeyboardMarkup(keyboard)


def build_category_menu(cat_id):
    cat = CATEGORIES[cat_id]
    keyboard = []
    for product in cat["products"]:
        keyboard.append(
            [InlineKeyboardButton(f"  {product['name']}", callback_data=f"prod:{product['id']}")]
        )
    keyboard.append(
        [InlineKeyboardButton("🔙 بازگشت به منوی اصلی", callback_data="back:main")]
    )
    return InlineKeyboardMarkup(keyboard)


def build_product_keyboard(product, parent_cat_id):
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🌐 مشاهده کامل در سایت", url=product["link"])],
            [
                InlineKeyboardButton(
                    "🔙 بازگشت به دسته",
                    callback_data=f"cat:{parent_cat_id}",
                )
        …
