import tkinter as tk
from conexion import crear_conexion

def guardar_venta(id_cliente, total):
    conexion = crear_conexion()
    if conexion:
        try:
            cursor = conexion.cursor()
            query = "INSERT INTO ventas (id_cliente, total, estado) VALUES (%s, %s, %s)"
            valores = (id_cliente, total, "pendiente")
            cursor.execute(query, valores)
            conexion.commit()
            print("Venta registrada con éxito.")
        except Exception as e:
            print(f"Error al guardar la venta: {e}")
        finally:
            conexion.close()

from tkinter import ttk, messagebox
from tkinter import simpledialog
import os

# Datos iniciales
productos = {
    "monturas": {"Nuvo001": 60, "Nuvo002": 70},
    "cristales": {"CR39": 23, "Policarbonato": 30}
}

vendedores = ["Vendedor 1", "Vendedor 2", "Vendedor 3"]

# Función para cargar y guardar el número de orden
def cargar_numero_orden():
    """Carga el número de orden desde un archivo."""
    if os.path.exists("contador_orden.txt"):
        with open("contador_orden.txt", "r") as archivo:
            return int(archivo.read().strip())
    return 1  # Inicia desde 1 si no existe el archivo

def guardar_numero_orden(numero):
    """Guarda el número de orden en un archivo."""
    with open("contador_orden.txt", "w") as archivo:
        archivo.write(str(numero))

# Variable global para el número de orden
numero_orden_actual = cargar_numero_orden()

def mostrar_ventas():
    """Ventana principal de ventas."""
    ventana_ventas = tk.Tk()
    ventana_ventas.title("Ventas")
    ventana_ventas.geometry("400x400")

    etiqueta = tk.Label(ventana_ventas, text="Ventana de Ventas", font=("Arial", 16))
    etiqueta.pack(pady=20)

    tk.Button(ventana_ventas, text="Nueva Venta", font=("Arial", 12),
              command=lambda: ventana_nueva_venta(ventana_ventas)).pack(pady=10)
        
    tk.Button(ventana_ventas, text="Reparación", font=("Arial", 12),
              command=lambda: ventana_reparacion(ventana_ventas)).pack(pady=10)

    tk.Button(ventana_ventas, text="Abonos", font=("Arial", 12),
              command=lambda: ventana_abonos(ventana_ventas)).pack(pady=10)

    tk.Button(ventana_ventas, text="Cerrar", font=("Arial", 12),
              command=ventana_ventas.destroy).pack(pady=10)

    ventana_ventas.mainloop()

def ventana_nueva_venta(ventana_padre):
    """Ventana para registrar una nueva venta."""
    global numero_orden_actual

    ventana_padre.withdraw()
    ventana_nueva = tk.Toplevel()
    ventana_nueva.title("Nueva Venta")
    ventana_nueva.geometry("500x500")

    # Marco de desplazamiento
    contenedor = tk.Frame(ventana_nueva)
    contenedor.pack(fill="both", expand=True)

    canvas = tk.Canvas(contenedor)
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar = ttk.Scrollbar(contenedor, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")

    frame_scrollable = tk.Frame(canvas)
    canvas.create_window((0, 0), window=frame_scrollable, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    def ajustar_scroll(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    frame_scrollable.bind("<Configure>", ajustar_scroll)

    # Número de orden
    tk.Label(frame_scrollable, text=f"Número de Orden: {numero_orden_actual}", font=("Arial", 14), fg="blue").pack(pady=10)

    # Datos del cliente
    tk.Label(frame_scrollable, text="Datos del Cliente", font=("Arial", 14)).pack(pady=10)

    labels_cliente = ["Nombre", "Cédula", "Teléfono", "Dirección", "Edad", "Doctor"]
    entradas_cliente = {}
    for label in labels_cliente:
        frame = tk.Frame(frame_scrollable)
        frame.pack(pady=5, padx=20, anchor="w")
        tk.Label(frame, text=f"{label}:", font=("Arial", 12)).pack(side="left")
        entrada = tk.Entry(frame, font=("Arial", 12))
        entrada.pack(side="left", padx=10)
        entradas_cliente[label] = entrada

    # Selección de vendedor
    frame_vendedor = tk.Frame(frame_scrollable)
    frame_vendedor.pack(pady=5, padx=20, anchor="w")
    tk.Label(frame_vendedor, text="Vendedor:", font=("Arial", 12)).pack(side="left")
    vendedor_combo = ttk.Combobox(frame_vendedor, font=("Arial", 12), values=vendedores, state="readonly")
    vendedor_combo.pack(side="left", padx=10)

    # Fórmula oftálmica
    tk.Label(frame_scrollable, text="Fórmula Oftálmica", font=("Arial", 14)).pack(pady=10)
    labels_formula = ["OD", "OI", "ADD", "DP"]
    entradas_formula = {}
    for label in labels_formula:
        frame = tk.Frame(frame_scrollable)
        frame.pack(pady=5, padx=20, anchor="w")
        tk.Label(frame, text=f"{label}:", font=("Arial", 12)).pack(side="left")
        entrada = tk.Entry(frame, font=("Arial", 12))
        entrada.pack(side="left", padx=10)
        entradas_formula[label] = entrada

    # Selección de productos
    tk.Label(frame_scrollable, text="Selecciona los productos", font=("Arial", 14)).pack(pady=10)

    tk.Label(frame_scrollable, text="Montura:", font=("Arial", 12)).pack(pady=5)
    montura_combo = ttk.Combobox(frame_scrollable, font=("Arial", 12), values=list(productos["monturas"].keys()))
    montura_combo.pack(pady=5)

    tk.Label(frame_scrollable, text="Cristal:", font=("Arial", 12)).pack(pady=5)
    cristal_combo = ttk.Combobox(frame_scrollable, font=("Arial", 12), values=list(productos["cristales"].keys()))
    cristal_combo.pack(pady=5)

    # Mostrar el total
    total_label = tk.Label(frame_scrollable, text="Total: $0.00", font=("Arial", 14))
    total_label.pack(pady=10)

    descuento_aplicado = tk.DoubleVar(value=0)

    def calcular_total():
        montura = montura_combo.get()
        cristal = cristal_combo.get()
        total = productos["monturas"].get(montura, 0) + productos["cristales"].get(cristal, 0) - descuento_aplicado.get()
        total_label.config(text=f"Total: ${total:.2f}")

    tk.Button(frame_scrollable, text="Calcular Total", font=("Arial", 12),
              command=calcular_total).pack(pady=10)

    # Aplicar descuento
    def aplicar_descuento():
        clave = simpledialog.askstring("Clave de Descuento", "Ingresa la clave:")
        if clave == "0409":
            monto_descuento = simpledialog.askfloat("Descuento", "Ingresa el monto del descuento:")
            descuento_aplicado.set(monto_descuento)
            messagebox.showinfo("Descuento Aplicado", f"Se aplicó un descuento de ${monto_descuento:.2f}.")
        else:
            messagebox.showerror("Clave Incorrecta", "La clave ingresada es incorrecta.")

    tk.Button(frame_scrollable, text="Aplicar Descuento", font=("Arial", 12),
              command=aplicar_descuento).pack(pady=10)

    # Procesar venta
    def procesar_venta():
        global numero_orden_actual
        montura = montura_combo.get()
        cristal = cristal_combo.get()

        if not montura or not cristal:
            messagebox.showerror("Error", "Selecciona una montura y un cristal.")
            return

        numero_orden_actual += 1
        guardar_numero_orden(numero_orden_actual)
        messagebox.showinfo("Venta Procesada", f"Venta registrada con éxito. Número de orden: {numero_orden_actual - 1}.")
        ventana_nueva.destroy()
        ventana_padre.deiconify()

    tk.Button(frame_scrollable, text="Procesar Venta", font=("Arial", 12),
              command=procesar_venta).pack(pady=10)

    tk.Button(frame_scrollable, text="Volver", font=("Arial", 12),
              command=lambda: volver(ventana_padre, ventana_nueva)).pack(pady=10)

def ventana_abonos(ventana_padre):
    """Ventana para gestionar abonos de órdenes."""
    ventana_padre.withdraw()
    ventana_abono = tk.Toplevel()
    ventana_abono.title("Abonos")
    ventana_abono.geometry("400x400")

    tk.Label(ventana_abono, text="Gestión de Abonos", font=("Arial", 16)).pack(pady=20)

    # Solicitar número de orden
    numero_orden = simpledialog.askstring("Número de Orden", "Ingresa el número de orden:")

    # Simular datos de órdenes guardados (reemplazar con tu lógica de base de datos)
    datos_orden = {
        "total": 100,  # Total de la orden
        "abonos": [20, 30],  # Lista de abonos
    }

    if numero_orden:  # Verificar si el número de orden existe
        saldo_pendiente = datos_orden["total"] - sum(datos_orden["abonos"])
        tk.Label(ventana_abono, text=f"Total de la Orden: ${datos_orden['total']:.2f}", font=("Arial", 12)).pack()
        tk.Label(ventana_abono, text=f"Abonos Realizados: ${sum(datos_orden['abonos']):.2f}", font=("Arial", 12)).pack()
        tk.Label(ventana_abono, text=f"Saldo Pendiente: ${saldo_pendiente:.2f}", font=("Arial", 12), fg="red").pack()

        # Input para agregar un nuevo abono
        tk.Label(ventana_abono, text="Ingresa el monto del nuevo abono:", font=("Arial", 12)).pack(pady=10)
        entrada_abono = tk.Entry(ventana_abono, font=("Arial", 12))
        entrada_abono.pack(pady=5)

        def procesar_abono():
            try:
                nuevo_abono = float(entrada_abono.get())
                if nuevo_abono <= 0 or nuevo_abono > saldo_pendiente:
                    messagebox.showerror("Error", "Monto inválido.")
                    return
                saldo_pendiente_actualizado = saldo_pendiente - nuevo_abono
                messagebox.showinfo("Abono Procesado", f"Abono registrado con éxito.\nSaldo Pendiente: ${saldo_pendiente_actualizado:.2f}")
                ventana_abono.destroy()
                ventana_padre.deiconify()
            except ValueError:
                messagebox.showerror("Error", "Ingresa un monto válido.")

        tk.Button(ventana_abono, text="Procesar Abono", font=("Arial", 12), command=procesar_abono).pack(pady=20)
    else:
        messagebox.showerror("Error", "Número de orden no encontrado.")
        ventana_abono.destroy()
        ventana_padre.deiconify()

    tk.Button(ventana_abono, text="Volver", font=("Arial", 12), command=lambda: volver(ventana_padre, ventana_abono)).pack(pady=10)


def ventana_reparacion(ventana_padre):
    """Ventana para registrar reparaciones."""
    ventana_padre.withdraw()
    ventana_reparacion = tk.Toplevel()
    ventana_reparacion.title("Reparaciones")
    ventana_reparacion.geometry("400x400")

    tk.Label(ventana_reparacion, text="Reparaciones", font=("Arial", 16)).pack(pady=20)

    # Opciones de reparaciones y sus precios
    reparaciones = {
        "Cambio de Varilla": 5,
        "Cambio de Par de Varillas": 10,
        "Cambio de Plaquetas": 5,
        "Ajuste": 5,
        "Tornillo": 3
    }

    tk.Label(ventana_reparacion, text="Selecciona una reparación:", font=("Arial", 12)).pack(pady=10)
    reparacion_combo = ttk.Combobox(ventana_reparacion, values=list(reparaciones.keys()), state="readonly", font=("Arial", 12))
    reparacion_combo.pack(pady=5)

    # Seleccionar vendedor
    tk.Label(ventana_reparacion, text="Selecciona el vendedor:", font=("Arial", 12)).pack(pady=10)
    vendedor_combo = ttk.Combobox(ventana_reparacion, values=vendedores, state="readonly", font=("Arial", 12))
    vendedor_combo.pack(pady=5)

    # Mostrar el total
    total_label = tk.Label(ventana_reparacion, text="Total: $0.00", font=("Arial", 14))
    total_label.pack(pady=10)

    def calcular_total():
        reparacion = reparacion_combo.get()
        total = reparaciones.get(reparacion, 0)
        total_label.config(text=f"Total: ${total:.2f}")

    tk.Button(ventana_reparacion, text="Calcular Total", font=("Arial", 12), command=calcular_total).pack(pady=10)

    def procesar_reparacion():
        reparacion = reparacion_combo.get()
        vendedor = vendedor_combo.get()
        if not reparacion or not vendedor:
            messagebox.showerror("Error", "Selecciona una reparación y un vendedor.")
            return
        total = reparaciones.get(reparacion, 0)
        messagebox.showinfo("Reparación Procesada", f"Reparación registrada con éxito.\nTotal: ${total:.2f}")
        ventana_reparacion.destroy()
        ventana_padre.deiconify()

    tk.Button(ventana_reparacion, text="Procesar Reparación", font=("Arial", 12), command=procesar_reparacion).pack(pady=20)

    tk.Button(ventana_reparacion, text="Volver", font=("Arial", 12), command=lambda: volver(ventana_padre, ventana_reparacion)).pack(pady=10)

if __name__ == "__main__":
    mostrar_ventas()
