# ==========================
# TELEGRAM
# ==========================
import os

TOKEN = os.environ["BOT_TOKEN"]

CHANNEL_ID = int(
    os.environ["CHANNEL_ID"]
)


# ==========================
# FUENTES
# ==========================

AGENDA_URL = (
    "https://www.scholacantorumalcala.com/Agenda/"
)

GOOGLE_NEWS_RSS = (
    "https://news.google.com/rss/search?"
    "q=%22Schola+Cantorum%22+Alcal%C3%A1"
    "&hl=es&gl=ES&ceid=ES:es"
)

# ==========================
# BOT
# ==========================

CHECK_INTERVAL = 900

# ==========================
# BASE DE DATOS
# ==========================

DATABASE_FILE = "data/schola.db"

# ==========================
# RSS PROPIO
# ==========================

RSS_FILE = "data/rss.xml"

RSS_TITLE = (
    "Schola Cantorum Alcalá - Noticias y Eventos"
)

RSS_LINK = (
    "https://www.scholacantorumalcala.com/"
)

RSS_DESCRIPTION = (
    "Eventos oficiales y noticias relacionadas "
    "con la Schola Cantorum de Alcalá de Henares"
)