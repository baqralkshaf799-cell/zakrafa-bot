import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

def zakhraf(text):
    m = {'a':'𝕒','b':'𝕓','c':'𝕔','d':'𝕕','e':'𝕖','f':'𝕗','g':'𝕘','h':'𝕙','i':'𝕚','j':'𝕛','k':'𝕜','l':'𝕝','m':'𝕞','n':'𝕟','o':'𝕠','p':'𝕡','q':'𝕢','r':'𝕣','s':'𝕤','t':'𝕥','u':'𝕦','v':'𝕧','w':'𝕨','x':'𝕩','y':'𝕪','z':'𝕫','A':'𝔸','B':'𝔹','C':'ℂ','D':'𝔻','E':'𝔼','F':'𝔽','G':'𝔾','H':'ℍ','I':'𝕀','J':'𝕁','K':'𝕂','L':'𝕃','M':'𝕄','N':'ℕ','O':'𝕆','P':'ℙ','Q':'ℚ','R':'ℝ','S':'𝕊','T':'𝕋','U':'𝕌','V':'𝕍','W':'𝕎','X':'𝕏','Y':'𝕐','Z':'ℤ','ا':'آ','ب':'ٻ','ت':'ٺ','ث':'ٽ','ج':'ڃ','ح':'حٍ','خ':'خـ','د':'دِ','ذ':'ذِ','ر':'رٍ','ز':'زْ','س':'سـ','ش':'شـ','ص':'صـ','ض':'ضـ','ط':'طـ','ظ':'ظـ','ع':'عـ','غ':'غـ','ف':'فـ','ق':'قـ','ك':'كـ','ل':'لـ','م':'مـ','ن':'نـ','ه':'هـ','و':'وْ','ي':'يـ'}
    return ''.join(m.get(c, c) for c in text)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("اهلا بيك 🔥\nدزلي اي اسم وانا ازخرفه الك")

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"✨ {zakhraf(text)}\n\nدز اسم ثاني 👇")

def main():
    token = os.environ.get("BOT_TOKEN")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()

if __name__ == "__main__":
    main()
