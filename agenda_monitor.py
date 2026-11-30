import hashlib
import re

import requests

from database import (
    evento_existe,
    guardar_evento
)

from config import AGENDA_URL


def generar_hash(texto):

    return hashlib.md5(
        texto.encode("utf-8")
    ).hexdigest()


def extraer_eventos():

    eventos = []

    try:

        respuesta = requests.get(
            AGENDA_URL,
            timeout=20
        )

        texto = respuesta.text

        bloques = re.split(
            r"(Concierto|Encuentro|Aventuras|Tardes)",
            texto,
            flags=re.IGNORECASE
        )

        for bloque in bloques:

            bloque = bloque.strip()

            if len(bloque) < 40:
                continue

            lineas = [
                x.strip()
                for x in bloque.split("\n")
                if x.strip()
            ]

            if len(lineas) < 2:
                continue

            titulo = lineas[0][:150]

            fecha = ""

            lugar = ""

            for linea in lineas:

                if re.search(
                    r"\d{4}",
                    linea
                ):
                    fecha = linea[:150]

                if any(x in linea.lower() for x in [
                    "iglesia",
                    "auditorio",
                    "teatro",
                    "parroquia",
                    "catedral",
                    "capilla",
                    "sala"
                ]):
                    lugar = linea[:150]

            hash_id = generar_hash(
                titulo + fecha + lugar
            )

            eventos.append({
                "hash": hash_id,
                "titulo": titulo,
                "fecha": fecha,
                "lugar": lugar,
                "url": AGENDA_URL
            })

    except Exception as e:

        print(
            "Error Agenda:",
            e
        )

    return eventos


def obtener_eventos_nuevos():

    nuevos = []

    eventos = extraer_eventos()

    for evento in eventos:

        if evento_existe(
            evento["hash"]
        ):
            continue

        guardar_evento(
            evento["hash"],
            evento["titulo"],
            evento["fecha"],
            evento["lugar"],
            evento["url"]
        )

        nuevos.append(evento)

    return nuevos
