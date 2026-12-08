import asyncio

from telegram import Bot
from telegram.constants import ParseMode

from config import (
    TOKEN,
    CHANNEL_ID,
    CHECK_INTERVAL
)

from agenda_monitor import (
    obtener_eventos_nuevos
)

from news_monitor import (
    obtener_noticias_nuevas
)

from rss_generator import (
    generar_rss
)

from database import (
    total_eventos,
    total_noticias
)

bot = Bot(TOKEN)


async def publicar_evento(evento):

    mensaje = f"""
🎵 NUEVO EVENTO EN LA AGENDA

📌 {evento['titulo']}

📅 {evento['fecha']}

📍 {evento['lugar']}

🔗 {evento['url']}
"""

    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=mensaje
    )


async def publicar_noticia(noticia):

    mensaje = f"""
📰 NUEVA MENCIÓN EN PRENSA

📌 {noticia['titulo']}

⭐ Puntuación: {noticia['score']}

🔗 {noticia['url']}
"""

    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=mensaje
    )


async def publicar_estado_inicio():

    texto = f"""
✅ ScholaNewsBot iniciado

🎵 Eventos almacenados:
{total_eventos()}

📰 Noticias almacenadas:
{total_noticias()}
"""

    await bot.send_message(
        chat_id=CHANNEL_ID,
        text=texto
    )


async def ciclo():

    try:
        await publicar_estado_inicio()
    except Exception as e:
        print(f"Error enviando mensaje inicial: {e}")

    while True:

        try:

            eventos = (
                obtener_eventos_nuevos()
            )

            for evento in eventos:

                await publicar_evento(
                    evento
                )

        except Exception as e:

            print(
                "Error eventos:",
                e
            )

        try:

            noticias = (
                obtener_noticias_nuevas()
            )

            for noticia in noticias:

                await publicar_noticia(
                    noticia
                )

        except Exception as e:

            print(
                "Error noticias:",
                e
            )

        try:

            generar_rss()

        except Exception as e:

            print(
                "Error RSS:",
                e
            )

        await asyncio.sleep(
            CHECK_INTERVAL
        )


if __name__ == "__main__":

    print(
        "ScholaNewsBot iniciado..."
    )

    asyncio.run(
        ciclo()
    )