# ui/comisiones.py
import tkinter as tk
from tkinter import messagebox

class ComisionesWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Cálculo de Comisiones", font=("Helvetica", 14))
        self.label.pack(pady=20)

        self.vendedor_label = tk.Label(self, text="Vendedor:")
        self.vendedor_label.pack()
        self.vendedor_entry = tk.Entry(self)
        self.vendedor_entry.pack(pady=5)

        self.total_ventas_label = tk.Label(self, text="Total de Ventas:")
        self.total_ventas_label.pack()
        self.total_ventas_entry = tk.Entry(self)
        self.total_ventas_entry.pack(pady=5)

        self.comision_label = tk.Label(self, text="Comisión (en %):")
        self.comision_label.pack()
        self.comision_entry = tk.Entry(self)
        self.comision_entry.pack(pady=5)

        self.calcular_button = tk.Button(self, text="Calcular Comisión", command=self.calcular_comision)
        self.calcular_button.pack(pady=10)

    def calcular_comision(self):
        vendedor = self.vendedor_entry.get()
        total_ventas = float(self.total_ventas_entry.get())
        comision = float(self.comision_entry.get())

        comision_total = (total_ventas * comision) / 100
        messagebox.showinfo("Comisión", f"La comisión de {vendedor} es: {comision_total} USD")
