import feedparser

from config import GOOGLE_NEWS_RSS

from database import (
    noticia_existe,
    guardar_noticia
)

from filters import (
    calcular_puntuacion
)


def obtener_noticias_nuevas():

    nuevas = []

    try:

        feed = feedparser.parse(
            GOOGLE_NEWS_RSS
        )

        for entry in feed.entries:

            titulo = entry.title

            url = entry.link

            descripcion = getattr(
                entry,
                "summary",
                ""
            )

            if noticia_existe(url):
                continue

            score = calcular_puntuacion(
                titulo,
                descripcion,
                url
            )

            if score < 8:
                continue

            guardar_noticia(
                titulo,
                url,
                "Google News",
                score
            )

            nuevas.append({
                "titulo": titulo,
                "url": url,
                "score": score
            })

    except Exception as e:

        print(
            "Error Google News:",
            e
        )

    return nuevas