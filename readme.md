# ScholaNewsBot

Bot de Telegram para la Schola Cantorum de Alcalá de Henares.

Funciones:

✅ Vigilancia automática de la Agenda oficial

✅ Detección de nuevos conciertos

✅ Vigilancia de Google News

✅ Filtros anti-falsos positivos

✅ Generación de RSS propio

✅ Evita publicaciones duplicadas

✅ Base de datos SQLite

✅ Publicación automática en canal Telegram

-------------------------------------------------------

REQUISITOS

Python 3.12+

Instalar dependencias:

pip install -r requirements.txt

-------------------------------------------------------

CREAR BOT

1. Abrir Telegram

2. Buscar:

@BotFather

3. Ejecutar:

/newbot

4. Copiar el token

5. Editar config.py

TOKEN = "TU_TOKEN"

-------------------------------------------------------

OBTENER ID DEL CANAL

Añadir el bot como administrador.

Enviar un mensaje al canal.

Ejecutar temporalmente:

from telegram import Bot
import asyncio

TOKEN = "TU_TOKEN"

async def main():

    bot = Bot(TOKEN)

    updates = await bot.get_updates()

    print(updates)

asyncio.run(main())

Buscar un valor similar a:

-1001234567890

y ponerlo en config.py

-------------------------------------------------------

EJECUTAR

python bot.py

-------------------------------------------------------

PRIMERA EJECUCION

El bot:

1. Crea la base SQLite.

2. Analiza la Agenda oficial.

3. Analiza Google News.

4. Publica novedades.

5. Genera rss.xml

-------------------------------------------------------

FUENTES

Agenda oficial:

https://www.scholacantorumalcala.com/Agenda/

Google News RSS

-------------------------------------------------------

BASE DE DATOS

data/schola.db

-------------------------------------------------------

RSS

data/rss.xml

-------------------------------------------------------

FRECUENCIA

15 minutos
(configurable en config.py)

-------------------------------------------------------

AUTOR

Proyecto ScholaNewsBot