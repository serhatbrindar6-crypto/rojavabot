from telegram import ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup

def main_menu():
    return ReplyKeyboardMarkup([
        ["🚕 تكسي", "💊 دواء", "🍽️ مطعم"],
        ["🏪 متجر", "💵 سعر الصرف", "🎁 كود إحالة"],
        ["📢 إعلانات", "👤 حسابي", "📞 كلمنا"]
    ], resize_keyboard=True)

def partner_menu():
    return ReplyKeyboardMarkup([
        ["📋 طلبات واردة", "💰 أرباحي", "🔄 تغيير الحالة"],
        ["🔙 رجوع"]
    ], resize_keyboard=True)

def admin_menu():
    return ReplyKeyboardMarkup([
        ["👥 المستخدمين", "🤝 طلبات شراكة", "📊 إحصائيات"],
        ["💰 سعر الصرف", "📢 بث", "🎁 نظام الإحالة"],
        ["🔙 رجوع"]
    ], resize_keyboard=True)

def cancel_kb():
    return ReplyKeyboardMarkup([["❌ إلغاء"]], resize_keyboard=True)

def referral_inline(ref_code, bot_username):
    share_text = f"🎁 انضم لـ RojavaGo بكودي واحصل على 15 نقطة!\nكودي: {ref_code}\n@RojavaGoBot"
    return InlineKeyboardMarkup([[
        InlineKeyboardButton("📤 شارك مع صديق", switch_inline_query=share_text)
    ]])

def onboarding_kb():
    return ReplyKeyboardMarkup([
        ["🚗 سائق", "🏥 صيدلية", "🏪 متجر"],
        ["🔙 رجوع"]
    ], resize_keyboard=True)