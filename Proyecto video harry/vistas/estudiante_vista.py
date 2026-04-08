import tkinter as tk
from tkinter import ttk

class EstudianteVista:

    def __init__(self, root, controlador):
        self.controlador = controlador
        self.root = root
        self.root.title("Gestión de Estudiantes")

        # Campos
        tk.Label(root, text="Nombre").grid(row=0, column=0)
        self.nombre = tk.Entry(root)
        self.nombre.grid(row=0, column=1)

        tk.Label(root, text="Edad").grid(row=1, column=0)
        self.edad = tk.Entry(root)
        self.edad.grid(row=1, column=1)

        tk.Label(root, text="Carrera").grid(row=2, column=0)
        self.carrera = tk.Entry(root)
        self.carrera.grid(row=2, column=1)

        # Botones
        tk.Button(root, text="Agregar", command=self.agregar).grid(row=3, column=0)
        tk.Button(root, text="Actualizar", command=self.actualizar).grid(row=3, column=1)
        tk.Button(root, text="Eliminar", command=self.eliminar).grid(row=3, column=2)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("ID", "Nombre", "Edad", "Carrera"), show="headings")
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Edad", text="Edad")
        self.tabla.heading("Carrera", text="Carrera")
        self.tabla.grid(row=4, column=0, columnspan=3)

        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

        self.cargar_datos()

    def cargar_datos(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for est in self.controlador.obtener_estudiantes():
            self.tabla.insert("", "end", values=est)

    def seleccionar(self, event):
        item = self.tabla.selection()[0]
        valores = self.tabla.item(item, "values")

        self.id_seleccionado = valores[0]

        self.nombre.delete(0, tk.END)
        self.nombre.insert(0, valores[1])

        self.edad.delete(0, tk.END)
        self.edad.insert(0, valores[2])

        self.carrera.delete(0, tk.END)
        self.carrera.insert(0, valores[3])

    def agregar(self):
        self.controlador.agregar_estudiante(
            self.nombre.get(),
            int(self.edad.get()),
            self.carrera.get()
        )
        self.cargar_datos()

    def actualizar(self):
        self.controlador.actualizar_estudiante(
            self.id_seleccionado,
            self.nombre.get(),
            int(self.edad.get()),
            self.carrera.get()
        )
        self.cargar_datos()

    def eliminar(self):
        self.controlador.eliminar_estudiante(self.id_seleccionado)
        self.cargar_datos()