# ui/inventario.py
import tkinter as tk
from tkinter import messagebox

class InventarioWindow(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Inventario de Monturas y Cristales", font=("Helvetica", 14))
        self.label.pack(pady=20)

        self.montura_label = tk.Label(self, text="Monturas:")
        self.montura_label.pack()
        self.montura_listbox = tk.Listbox(self)
        self.montura_listbox.pack(pady=5)

        self.cristal_label = tk.Label(self, text="Cristales:")
        self.cristal_label.pack()
        self.cristal_listbox = tk.Listbox(self)
        self.cristal_listbox.pack(pady=5)

        self.add_button = tk.Button(self, text="Agregar al Inventario", command=self.agregar_inventario)
        self.add_button.pack(pady=10)

    def agregar_inventario(self):
        # Lógica para agregar montura y cristal al inventario
        montura = self.montura_listbox.get(tk.ACTIVE)
        cristal = self.cristal_listbox.get(tk.ACTIVE)
        
        if montura and cristal:
            messagebox.showinfo("Inventario", f"Montura: {montura} y Cristal: {cristal} agregados con éxito")
        else:
            messagebox.showerror("Inventario", "Selecciona una montura y un cristal")
