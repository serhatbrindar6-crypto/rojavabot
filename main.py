import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from config import BOT_TOKEN
from handlers.user import start, user_handler
from handlers.partner import partner_panel, partner_handler
from handlers.admin import admin_panel, admin_handler
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("partner", partner_panel))
    app.add_handler(user_handler)
    app.add_handler(partner_handler)
    app.add_handler(admin_handler)
    print("✅ RojavaAgent 🚀")
    app.run_polling()
if __name__ == "__main__": main()
