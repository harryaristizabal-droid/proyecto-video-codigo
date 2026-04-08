from base_datos import conectar

class EstudianteModelo:

    def obtener_todos(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM estudiantes")
        datos = cursor.fetchall()
        conexion.close()
        return datos

    def insertar(self, nombre, edad, carrera):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO estudiantes (nombre, edad, carrera) VALUES (?, ?, ?)",
            (nombre, edad, carrera)
        )
        conexion.commit()
        conexion.close()

    def actualizar(self, id, nombre, edad, carrera):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE estudiantes SET nombre=?, edad=?, carrera=? WHERE id=?",
            (nombre, edad, carrera, id)
        )
        conexion.commit()
        conexion.close()

    def eliminar(self, id):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM estudiantes WHERE id=?", (id,))
        conexion.commit()
        conexion.close()