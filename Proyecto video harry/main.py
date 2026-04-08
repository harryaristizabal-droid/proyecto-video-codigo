import tkinter as tk
from base_datos import crear_tabla
from controladores.estudiante_controlador import EstudianteControlador
from vistas.estudiante_vista import EstudianteVista

def main():
    crear_tabla()

    root = tk.Tk()
    controlador = EstudianteControlador()
    app = EstudianteVista(root, controlador)

    root.mainloop()

if __name__ == "__main__":
    main()