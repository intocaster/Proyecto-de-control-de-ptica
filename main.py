import tkinter as tk
from tkinter import ttk, messagebox
import os

# Función para validar el inicio de sesión
def validar_login():
    usuario = combo_usuario.get()
    clave = entry_clave.get()

    # Validar las credenciales según el rol
    if usuario == "Administrador" and clave == "admin123":
        abrir_menu_principal("Administrador")
    elif usuario == "Supervisor" and clave == "supervisor123":
        abrir_menu_principal("Supervisor")
    elif usuario == "Vendedor" and clave == "ventas123":
        abrir_menu_principal("Vendedor")
    else:
        messagebox.showerror("Error", "Credenciales incorrectas")

# Función para abrir el menú principal según el rol
def abrir_menu_principal(rol):
    ventana_login.destroy()  # Cerrar ventana de login
    ventana_menu = tk.Tk()
    ventana_menu.title(f"Menú Principal - Rol: {rol}")
    ventana_menu.geometry("400x400")
    
    # Etiqueta de bienvenida
    etiqueta_bienvenida = tk.Label(ventana_menu, text=f"Bienvenido, {rol}", font=("Arial", 14))
    etiqueta_bienvenida.pack(pady=20)

    # Lista de botones y sus rutas por rol
    botones_por_rol = {
        "Administrador": [
            ("Caja", "programa/ui/caja.py"),
            ("Clientes", "programa/ui/clientes.py"),
            ("Configuración", "programa/ui/configuracion.py"),
            ("Comisiones", "programa/ui/comisiones.py"),
            ("Inventario", "programa/ui/inventario.py"),
            ("Reportes", "programa/ui/reportes.py"),
            ("Ventas", "programa/ui/ventas.py"),
            ("Salir", None)
        ],
        "Supervisor": [
            ("Clientes", "programa/ui/clientes.py"),
            ("Configuración", "programa/ui/configuracion.py"),
            ("Comisiones", "programa/ui/comisiones.py"),
            ("Inventario", "programa/ui/inventario.py"),
            ("Reportes", "programa/ui/reportes.py"),
            ("Salir", None)
        ],
        "Vendedor": [
            ("Caja", "programa/ui/caja.py"),
            ("Clientes", "programa/ui/clientes.py"),
            ("Ventas", "programa/ui/ventas.py"),
            ("Salir", None)
        ]
    }

    botones = botones_por_rol[rol]

    # Crear los botones
    for texto, archivo in botones:
        if archivo:
            comando = lambda ruta=archivo: abrir_archivo(ruta)
        else:
            comando = ventana_menu.destroy  # Cierra la ventana si es el botón "Salir"
        
        boton = tk.Button(ventana_menu, text=texto, width=20, height=2, command=comando)
        boton.pack(pady=5)

    ventana_menu.mainloop()

# Función para abrir un archivo del módulo
def abrir_archivo(ruta):
    if os.path.exists(ruta):
        os.system(f"python {ruta}")  # Ejecuta el archivo correspondiente
    else:
        messagebox.showerror("Error", f"No se encontró el archivo: {ruta}")

# Crear ventana de inicio de sesión
ventana_login = tk.Tk()
ventana_login.title("Sistema de Óptica - Login")
ventana_login.geometry("300x200")

# Etiqueta para seleccionar usuario
label_usuario = tk.Label(ventana_login, text="Usuario:")
label_usuario.pack(pady=5)

# Lista desplegable de usuarios
combo_usuario = ttk.Combobox(ventana_login, values=["Administrador", "Supervisor", "Vendedor"], state="readonly")
combo_usuario.pack(pady=5)
combo_usuario.current(0)  # Selección predeterminada

# Etiqueta y campo de contraseña
label_clave = tk.Label(ventana_login, text="Contraseña:")
label_clave.pack(pady=5)
entry_clave = tk.Entry(ventana_login, show="*")
entry_clave.pack(pady=5)

# Botón para iniciar sesión
boton_login = tk.Button(ventana_login, text="Iniciar sesión", command=validar_login)
boton_login.pack(pady=10)

ventana_login.mainloop()
