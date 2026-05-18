from telegram import Update
from telegram.ext import ContextTypes, MessageHandler, filters
from keyboards import partner_menu
async def partner_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤝 لوحة الشريك", reply_markup=partner_menu())
async def handle_partner(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text
    if t == "📋 طلبات واردة": await update.message.reply_text("لا يوجد طلبات 📭")
    elif t == "💰 أرباحي": await update.message.reply_text("رصيدك: 0 💵")
    elif t == "🔄 تغيير الحالة": await update.message.reply_text("اختر: متاح ✅ | مشغول ❌")
    elif t == "🔙 رجوع":
        from handlers.user import start
        await start(update, context)
partner_handler = MessageHandler(filters.Regex("^(📋 طلبات واردة|💰 أرباحي|🔄 تغيير الحالة|🔙 رجوع)$"), handle_partner)
