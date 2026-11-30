import sqlite3

from config import (
    DATABASE_FILE,
    RSS_FILE,
    RSS_TITLE,
    RSS_LINK,
    RSS_DESCRIPTION
)


def generar_rss():

    conn = sqlite3.connect(
        DATABASE_FILE
    )

    cursor = conn.cursor()

    cursor.execute("""
    SELECT titulo,
           url,
           fecha_detectado
    FROM noticias
    ORDER BY fecha_detectado DESC
    LIMIT 50
    """)

    noticias = cursor.fetchall()

    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
<title>{RSS_TITLE}</title>
<link>{RSS_LINK}</link>
<description>{RSS_DESCRIPTION}</description>
"""

    for noticia in noticias:

        titulo = noticia[0]
        enlace = noticia[1]
        fecha = noticia[2]

        rss += f"""
<item>
<title><![CDATA[{titulo}]]></title>
<link>{enlace}</link>
<guid>{enlace}</guid>
<pubDate>{fecha}</pubDate>
</item>
"""

    rss += """
</channel>
</rss>
"""

    with open(
        RSS_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(rss)

    conn.close()