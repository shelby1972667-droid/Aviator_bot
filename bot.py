import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✈️ Bienvenue sur AVIATOR BOT !\n\n"
        "Envoie /analyse suivi des derniers multiplicateurs.\n\n"
        "Exemple : /analyse 1.20 2.50 1.10 5.00 3.00"
    )

async def analyse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        valeurs = [float(x.replace(",", ".")) for x in context.args]

        if not valeurs or any(x < 1 for x in valeurs):
            raise ValueError

        moyenne = sum(valeurs) / len(valeurs)
        petits = sum(x < 2 for x in valeurs)
        grands = sum(x >= 2 for x in valeurs)

        message = (
            "📊 ANALYSE AVIATOR\n\n"
            f"Nombre de manches : {len(valeurs)}\n"
            f"Moyenne : {moyenne:.2f}x\n"
            f"Multiplicateurs sous 2x : {petits}\n"
            f"Multiplicateurs de 2x ou plus : {grands}\n\n"
            "⚠️ Ces statistiques ne prédisent pas "
            "le prochain résultat."
        )

        await update.message.reply_text(message)

    except ValueError:
        await update.message.reply_text(
            "Format incorrect ! Exemple :\n"
            "/analyse 1.20 2.50 3.00 5.00"
        )

def main():
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("BOT_TOKEN manquant")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("analyse", analyse))

    app.run_polling()

if __name__ == "__main__":
    main()