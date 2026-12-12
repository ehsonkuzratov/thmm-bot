import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
TOKEN = os.getenv("BOT_TOKEN")
logging.basicConfig(level=logging.INFO)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("🎓 Кор меҷӯям", callback_data="student")],[InlineKeyboardButton("🏢 Вакансия медиҳам", callback_data="employer")],[InlineKeyboardButton("📋 Вакансияҳои нав", callback_data="vacancies")]]
    await update.message.reply_text("Салом! 👋\n\nМан боти Кор дар Хуҷанд ҳастам.", reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "vacancies":
        await query.message.reply_text("🔴 ВАКАНСИЯҲО:\n\n1️⃣ Промоутер - 150 с / рӯз\n2️⃣ Оператор - 2800 с\n3️⃣ Кассир - хӯрок ройгон")
    else:
        await query.message.reply_text("Нависед: Ном, синну сол, кадом кор?")
def keep_alive():
    port = int(os.environ.get("PORT", 10000))
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot is alive")
        def log_message(self, *a):
            pass
    threading.Thread(target=lambda: HTTPServer(("0.0.0.0", port), H).serve_forever(), daemon=True).start()

keep_alive()

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
