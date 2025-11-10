import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypest

mise_min = 1000
mise_max = 10000

def creer_grille():
    nb_clicks = random.randint(1, 3)
    positions_click = random.sample(range(25), nb_clicks)
    grille = ""
    for i in range(5):
        ligne = ""
        for j in range(5):
            index = i * 5 + j
            if index in positions_click:
                ligne += "⭐️ "
            else:
                ligne += "🟦 "
        grille += ligne + "\n"
    return grille

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bienvenue sur le bot Mines Casino 🎮\n"
        "Voici un pronostic Mines pour toi :\n\n"
        + creer_grille()
    )

if __name__ == '__main__':
    TOKEN = '8326725210:AAHYdPcAeExAxq5CA-8s3PrF3aDgBiAUYtQ'  # Remplace par ton token

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))

    print("Bot démarré...")
    app.run_polling()
