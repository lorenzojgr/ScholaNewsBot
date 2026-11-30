from urllib.parse import urlparse

MEDIOS_CONFIANZA = {
    "scholacantorumalcala.com",
    "dream-alcala.com",
    "diariodealcala.es",
    "ayto-alcaladehenares.es",
    "uah.es",
    "obispadoalcala.org"
}

PALABRAS_FUERTES = [
    "schola cantorum de alcalá de henares",
    "schola cantorum alcalá",
    "coro schola cantorum",
]

CONTEXTO_LOCAL = [
    "alcalá",
    "alcalá de henares",
    "catedral magistral",
    "universidad de alcalá",
    "complutum",
]

CONTEXTO_MUSICAL = [
    "coro",
    "coral",
    "concierto",
    "polifonía",
    "director",
    "cantores",
    "música sacra",
    "orquesta",
    "ensayo"
]

EXCLUSIONES = [
    "schola cantorum basiliensis",
    "schola cantorum paris",
    "schola cantorum de venezuela",
    "schola cantorum oxford",
    "schola cantorum london"
]


def obtener_dominio(url):

    try:
        return urlparse(url).netloc.replace("www.", "")
    except Exception:
        return ""


def calcular_puntuacion(titulo, descripcion, url):

    texto = f"{titulo} {descripcion}".lower()

    for excl in EXCLUSIONES:
        if excl in texto:
            return -999

    score = 0

    for palabra in PALABRAS_FUERTES:
        if palabra in texto:
            score += 10

    for palabra in CONTEXTO_LOCAL:
        if palabra in texto:
            score += 5

    for palabra in CONTEXTO_MUSICAL:
        if palabra in texto:
            score += 2

    dominio = obtener_dominio(url)

    if dominio in MEDIOS_CONFIANZA:
        score += 5

    return score