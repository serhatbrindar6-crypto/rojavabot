from telegram import Update
from telegram.ext import ContextTypes, MessageHandler, filters
from database import Session, User
from keyboards import main_menu, cancel_kb
session = Session()
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat.id
    user = session.query(User).filter_by(chat_id=chat).first()
    if not user:
        session.add(User(chat_id=chat, name=update.effective_user.full_name))
        session.commit()
    await update.message.reply_text("🚖 <b>RojavaAgent</b> — ديريك\nخدمات متكاملة ل وشرق سوريا", parse_mode="HTML", reply_markup=main_menu())
SERVICE_MAP = {"🚕 تكسي": "🚕 أرسل: من أين → إلى أين","💊 دواء": "💊 أرسل اسم الدواء","🍽️ مطعم": "🍽️ أرسل طلبك","💵 سعر الصرف": "💵 أسعار الصرف اليوم","🛒 سوق": "🛒 تصفح المنتجات","➕ إعلان": "📝 أرسل عنوان الإعلان","📢 إعلانات": "📢 أحدث الإعلانات","📞 كلمنا": "📞 @RojavaAgentSupport"}
async def handle_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text in SERVICE_MAP: await update.message.reply_text(SERVICE_MAP[text], reply_markup=cancel_kb())
    elif text == "❌ إلغاء": await update.message.reply_text("تم ✅", reply_markup=main_menu())
user_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu)
