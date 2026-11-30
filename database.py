import sqlite3

from config import DATABASE_FILE


def get_connection():

    conn = sqlite3.connect(
        DATABASE_FILE,
        check_same_thread=False
    )

    return conn


conn = get_connection()

cursor = conn.cursor()

# ==========================
# EVENTOS
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS eventos(
    hash TEXT PRIMARY KEY,
    titulo TEXT,
    fecha TEXT,
    lugar TEXT,
    url TEXT,
    fecha_detectado TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# ==========================
# NOTICIAS
# ==========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS noticias(
    url TEXT PRIMARY KEY,
    titulo TEXT,
    fuente TEXT,
    score INTEGER,
    fecha_detectado TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()


# ==========================
# EVENTOS
# ==========================

def evento_existe(hash_id):

    cursor.execute(
        "SELECT hash FROM eventos WHERE hash=?",
        (hash_id,)
    )

    return cursor.fetchone() is not None


def guardar_evento(
    hash_id,
    titulo,
    fecha,
    lugar,
    url
):

    cursor.execute("""
    INSERT OR IGNORE INTO eventos(
        hash,
        titulo,
        fecha,
        lugar,
        url
    )
    VALUES(
        ?,
        ?,
        ?,
        ?,
        ?
    )
    """, (
        hash_id,
        titulo,
        fecha,
        lugar,
        url
    ))

    conn.commit()


# ==========================
# NOTICIAS
# ==========================

def noticia_existe(url):

    cursor.execute(
        "SELECT url FROM noticias WHERE url=?",
        (url,)
    )

    return cursor.fetchone() is not None


def guardar_noticia(
    titulo,
    url,
    fuente,
    score
):

    cursor.execute("""
    INSERT OR IGNORE INTO noticias(
        titulo,
        url,
        fuente,
        score
    )
    VALUES(
        ?,
        ?,
        ?,
        ?
    )
    """, (
        titulo,
        url,
        fuente,
        score
    ))

    conn.commit()


# ==========================
# ESTADISTICAS
# ==========================

def total_eventos():

    cursor.execute(
        "SELECT COUNT(*) FROM eventos"
    )

    return cursor.fetchone()[0]


def total_noticias():

    cursor.execute(
        "SELECT COUNT(*) FROM noticias"
    )

    return cursor.fetchone()[0]


def ultimos_eventos(limite=5):

    cursor.execute("""
    SELECT titulo, fecha
    FROM eventos
    ORDER BY fecha_detectado DESC
    LIMIT ?
    """, (limite,))

    return cursor.fetchall()