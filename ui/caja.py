import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import csv
from datetime import datetime


def main():
    # Crear la ventana del módulo
    ventana_caja = tk.Tk()
    ventana_caja.title("Módulo de Caja")
    ventana_caja.geometry("600x600")  # Tamaño de la ventana

    # Variables
    tasa_dia = tk.DoubleVar(value=0.0)
    total_orden = tk.DoubleVar(value=0.0)  # Este valor debería venir de otra ventana
    total_pagos = tk.DoubleVar(value=0.0)
    detalles_pagos = []

    # Archivo para guardar los registros diarios
    archivo_registro = "cierre_diario.csv"

    # Encabezado
    tk.Label(ventana_caja, text="Módulo de Caja", font=("Arial", 16)).pack(pady=20)

    # Botón para ingresar la tasa del día
    def establecer_tasa():
        try:
            nueva_tasa = simpledialog.askfloat("Tasa del Día", "Ingrese la tasa del día (Bs/$):")
            if nueva_tasa is not None and nueva_tasa > 0:
                tasa_dia.set(nueva_tasa)
                label_tasa.config(text=f"Tasa del Día: {nueva_tasa:.2f} Bs/$")
            else:
                messagebox.showerror("Error", "Ingrese una tasa válida.")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un valor numérico válido.")

    label_tasa = tk.Label(ventana_caja, text=f"Tasa del Día: {tasa_dia.get()} Bs/$", font=("Arial", 12), fg="green")
    label_tasa.pack()

    tk.Button(ventana_caja, text="Tasa del Día", font=("Arial", 12), command=establecer_tasa).pack(pady=5)

    # Total de la orden (ejemplo inicial, puedes modificarlo dinámicamente desde otras partes del programa)
    total_orden.set(100.00)  # Supongamos que la orden es de 100 dólares
    tk.Label(ventana_caja, text=f"Total de la Orden: ${total_orden.get():.2f}", font=("Arial", 14)).pack(pady=10)

    # Métodos de pago
    tk.Label(ventana_caja, text="Método de Pago:", font=("Arial", 12)).pack(pady=10)
    metodo_pago = ttk.Combobox(ventana_caja, values=["Zelle", "Efectivo $", "Efectivo Bs", "Punto de Venta", "Pago Móvil"], state="readonly", font=("Arial", 12))
    metodo_pago.pack(pady=5)

    # Entrada para monto del pago
    tk.Label(ventana_caja, text="Monto del Pago:", font=("Arial", 12)).pack(pady=10)
    entrada_pago = tk.Entry(ventana_caja, font=("Arial", 12))
    entrada_pago.pack(pady=5)

    # Detalles de los pagos
    tk.Label(ventana_caja, text="Detalles de Pagos:", font=("Arial", 12)).pack(pady=10)
    detalles_frame = tk.Frame(ventana_caja)
    detalles_frame.pack(pady=5, fill="x")

    detalles_text = tk.Text(detalles_frame, height=10, font=("Arial", 12))
    detalles_text.pack(side="left", fill="x", expand=True)

    scrollbar = tk.Scrollbar(detalles_frame, command=detalles_text.yview)
    scrollbar.pack(side="right", fill="y")
    detalles_text.config(yscrollcommand=scrollbar.set)

    def agregar_pago():
        """Agrega un pago al detalle."""
        try:
            monto = float(entrada_pago.get())
            metodo = metodo_pago.get()
            if not metodo:
                messagebox.showerror("Error", "Seleccione un método de pago.")
                return

            if metodo in ["Efectivo Bs", "Punto de Venta", "Pago Móvil"]:
                if tasa_dia.get() == 0:
                    messagebox.showerror("Error", "Debe establecer la tasa del día primero.")
                    return
                monto_dolares = monto / tasa_dia.get()
                detalles_pagos.append((metodo, monto, f"${monto_dolares:.2f}"))
                total_pagos.set(total_pagos.get() + monto_dolares)
            else:
                detalles_pagos.append((metodo, monto, f"${monto:.2f}"))
                total_pagos.set(total_pagos.get() + monto)

            # Actualizar detalles
            detalles_text.insert("end", f"{metodo}: {monto} ({detalles_pagos[-1][2]})\n")
            entrada_pago.delete(0, "end")

            # Validar si el total ha sido alcanzado
            if total_pagos.get() >= total_orden.get():
                messagebox.showinfo("Pago Completo", "El total de la orden ha sido cubierto.")
        except ValueError:
            messagebox.showerror("Error", "Ingrese un monto válido.")

    # Botón para agregar pagos
    tk.Button(ventana_caja, text="Agregar Pago", font=("Arial", 12), command=agregar_pago).pack(pady=10)

    # Total general
    total_label = tk.Label(ventana_caja, text=f"Total Pagado: ${total_pagos.get():.2f}", font=("Arial", 14))
    total_label.pack(pady=10)

    def actualizar_total():
        """Actualiza el total pagado."""
        total_label.config(text=f"Total Pagado: ${total_pagos.get():.2f}")

    total_pagos.trace_add("write", lambda *args: actualizar_total())

    def guardar_registro():
        """Guarda los detalles en un archivo CSV."""
        with open(archivo_registro, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            for detalle in detalles_pagos:
                writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), detalle[0], detalle[1], detalle[2]])
        messagebox.showinfo("Registro Guardado", "Los pagos se han registrado exitosamente.")

    def procesar():
        """Procesa la orden y guarda los detalles."""
        if total_pagos.get() >= total_orden.get():
            guardar_registro()
            messagebox.showinfo("Orden Procesada", "La orden ha sido procesada exitosamente.")
            ventana_caja.destroy()
        else:
            messagebox.showerror("Error", "El total pagado no cubre el monto de la orden.")

    # Botón de procesar
    tk.Button(ventana_caja, text="Procesar", font=("Arial", 12), command=procesar).pack(pady=20)

    # Botón de salir
    tk.Button(ventana_caja, text="Cerrar", command=ventana_caja.destroy).pack(pady=10)

    # Iniciar el loop de eventos
    ventana_caja.mainloop()


# Punto de entrada del programa
if __name__ == "__main__":
    main()
