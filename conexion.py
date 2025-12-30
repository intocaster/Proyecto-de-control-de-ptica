import mysql.connector
from mysql.connector import Error

def crear_conexion():
    try:
        conexion = mysql.connector.connect(
            host="localhost",
            user="USER",       # Reemplaza con tu usuario de MySQL
            password="1234",  # Reemplaza con tu contraseña de MySQL
            database="optica"
        )
        if conexion.is_connected():
            return conexion
    except Error as e:
        print(f"Error al conectar a la base de datos: {e}")
        return None
