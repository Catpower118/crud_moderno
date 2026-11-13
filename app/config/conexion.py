import mysql.connector
from mysql.connector import Error

class Conexion:
    def __init__(self):
        self.conn = None

    def connection(self, host, usuario, contrasena, database):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=usuario,
                password=contrasena,
                database=database
            )
            return True, "Conexión exitosa a la base de datos."
        except Error as err:
            return False, f"Error al conectar a la base de datos: {err}"
