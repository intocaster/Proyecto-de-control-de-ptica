# ui/clientes.py
import tkinter as tk
from tkinter import messagebox

class ClientesWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Base de Datos de Clientes", font=("Helvetica", 14))
        self.label.pack(pady=20)

        self.nombre_label = tk.Label(self, text="Nombre:")
        self.nombre_label.pack()
        self.nombre_entry = tk.Entry(self)
        self.nombre_entry.pack(pady=5)

        self.cedula_label = tk.Label(self, text="Cédula:")
        self.cedula_label.pack()
        self.cedula_entry = tk.Entry(self)
        self.cedula_entry.pack(pady=5)

        self.edad_label = tk.Label(self, text="Edad:")
        self.edad_label.pack()
        self.edad_entry = tk.Entry(self)
        self.edad_entry.pack(pady=5)

        self.direccion_label = tk.Label(self, text="Dirección:")
        self.direccion_label.pack()
        self.direccion_entry = tk.Entry(self)
        self.direccion_entry.pack(pady=5)

        self.telefono_label = tk.Label(self, text="Número de Teléfono:")
        self.telefono_label.pack()
        self.telefono_entry = tk.Entry(self)
        self.telefono_entry.pack(pady=5)

        self.doctor_label = tk.Label(self, text="Doctor:")
        self.doctor_label.pack()
        self.doctor_entry = tk.Entry(self)
        self.doctor_entry.pack(pady=5)

        self.save_button = tk.Button(self, text="Guardar Cliente", command=self.guardar_cliente)
        self.save_button.pack(pady=10)

    def guardar_cliente(self):
        # Lógica para guardar cliente en la base de datos
        nombre = self.nombre_entry.get()
        cedula = self.cedula_entry.get()
        edad = self.edad_entry.get()
        direccion = self.direccion_entry.get()
        telefono = self.telefono_entry.get()
        doctor = self.doctor_entry.get()

        # Aquí podrías agregar validación o guardar en una base de datos
        messagebox.showinfo("Clientes", f"Cliente {nombre} guardado con éxito")
