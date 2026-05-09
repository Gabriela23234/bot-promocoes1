from telegram import Bot
from telegram.ext import ApplicationBuilder
import asyncio

TOKEN = "8660140297:AAET3d2rPoshWrWOls6TxM45yT0RcB63I2U"

CHAT_ID = "@mercadolivrepromocoesgabi"

async def enviar_promocao():
    bot = Bot(token=TOKEN)

    while True:
        mensagem = """
🔥 PROMOÇÃO DO DIA 🔥

🛒 Produto incrível com desconto!

👉 https://mercadolivre.com/sec/5782229

#promocao #oferta
"""

        await bot.send_message(
            chat_id=CHAT_ID,
            text=mensagem
        )

        print("Promoção enviada!")

        await asyncio.sleep(3600)

async def main():
    app = ApplicationBuilder().token(TOKEN).build()

    print("Bot iniciado!")

    await enviar_promocao() 

asyncio.run(main())