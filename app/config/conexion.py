import mysql.connector
from mysql.connector import Error
from utils.logger import Logging
import traceback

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
            Logging.add_to_log("info", "se inicio sesion a la base de datos")
            return True, "Conexión exitosa a la base de datos."
        except Error as err:
            Logging.add_to_log("error", str(err))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Error al conectar a la base de datos"
