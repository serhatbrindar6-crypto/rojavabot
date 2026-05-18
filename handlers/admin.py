from telegram import Update
from telegram.ext import ContextTypes, MessageHandler, filters
from database import Session, User
from keyboards import admin_menu
from config import ADMIN_CHAT_ID
session = Session()
async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != ADMIN_CHAT_ID: await update.message.reply_text("⛔ غير مصرح"); return
    await update.message.reply_text("👑 لوحة التحكم", reply_markup=admin_menu())
async def handle_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_chat.id != ADMIN_CHAT_ID: return
    t = update.message.text
    if t == "👥 المستخدمين": await update.message.reply_text(f"👥 المستخدمين: {session.query(User).count()}")
    elif t == "🤝 طلبات شراكة": await update.message.reply_text("لا يوجد طلبات 📭")
    elif t == "📊 إحصائيات": await update.message.reply_text("📊 قريباً")
    elif t == "💰 سعر الصرف": await update.message.reply_text("أرسل: العملة سعر_الشراء سعر_البيع")
    elif t == "📢 بث": await update.message.reply_text("أرسل رسالة البث:")
    elif t == "🔙 رجوع":
        from handlers.user import start
        await start(update, context)
admin_handler = MessageHandler(filters.Regex("^(👥 المستخدمين|🤝 طلبات شراكة|📊 إحصائيات|💰 سعر الصرف|📢 بث|🔙 رجوع)$"), handle_admin)
