# ui/reportes.py
import tkinter as tk
from tkinter import messagebox

class ReportesWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Generación de Reportes de Ventas", font=("Helvetica", 14))
        self.label.pack(pady=20)

        self.fecha_inicio_label = tk.Label(self, text="Fecha de Inicio:")
        self.fecha_inicio_label.pack()
        self.fecha_inicio_entry = tk.Entry(self)
        self.fecha_inicio_entry.pack(pady=5)

        self.fecha_fin_label = tk.Label(self, text="Fecha de Fin:")
        self.fecha_fin_label.pack()
        self.fecha_fin_entry = tk.Entry(self)
        self.fecha_fin_entry.pack(pady=5)

        self.generar_button = tk.Button(self, text="Generar Reporte", command=self.generar_reporte)
        self.generar_button.pack(pady=10)

    def generar_reporte(self):
        fecha_inicio = self.fecha_inicio_entry.get()
        fecha_fin = self.fecha_fin_entry.get()

        # Lógica para generar el reporte de ventas
        messagebox.showinfo("Reporte", f"Generando reporte de ventas desde {fecha_inicio} hasta {fecha_fin}")
