import sqlite3

def conectar():
    return sqlite3.connect("estudiantes.db")

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            edad INTEGER,
            carrera TEXT
        )
    """)

    conexion.commit()
    conexion.close()