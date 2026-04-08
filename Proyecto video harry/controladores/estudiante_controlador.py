from modelos.estudiante_modelo import EstudianteModelo

class EstudianteControlador:

    def __init__(self):
        self.modelo = EstudianteModelo()

    def obtener_estudiantes(self):
        return self.modelo.obtener_todos()

    def agregar_estudiante(self, nombre, edad, carrera):
        self.modelo.insertar(nombre, edad, carrera)

    def actualizar_estudiante(self, id, nombre, edad, carrera):
        self.modelo.actualizar(id, nombre, edad, carrera)

    def eliminar_estudiante(self, id):
        self.modelo.eliminar(id)