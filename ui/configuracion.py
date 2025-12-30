# ui/configuracion.py
import tkinter as tk
from tkinter import messagebox

class ConfiguracionWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Configuración del Sistema", font=("Helvetica", 14))
        self.label.pack(pady=20)

        self.agregar_vendedor_button = tk.Button(self, text="Agregar Vendedor", command=self.agregar_vendedor)
        self.agregar_vendedor_button.pack(pady=10)

    def agregar_vendedor(self):
        # Lógica para agregar un nuevo vendedor
        messagebox.showinfo("Configuración", "Nuevo vendedor agregado con éxito")
