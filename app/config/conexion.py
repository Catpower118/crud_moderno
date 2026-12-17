import mysql.connector
from mysql.connector import Error
from utils.logger import Logging
import traceback

class Conexion:
    def __init__(self):
        self.conn = None
        self._credenciales = None

    def connection(self, host, usuario, contrasena, database):
        self._credenciales = (host, usuario, contrasena, database)
        self._cerrar()
        return self._conectar()

    def disponible(self):
        """True si hay una conexion viva; si murio, intenta reconectar sola."""
        if self._credenciales is None:
            return False
        if self.conn is not None:
            try:
                if self.conn.is_connected():
                    return True
            except Error:
                pass
            Logging.add_to_log("warn", "conexion perdida, intentando reconectar")
            self._cerrar()
        ok, _ = self._conectar(reconexion=True)
        return ok

    def _conectar(self, reconexion=False):
        host, usuario, contrasena, database = self._credenciales
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=usuario,
                password=contrasena,
                database=database
            )
            if reconexion:
                Logging.add_to_log("info", "conexion restablecida con exito")
            else:
                Logging.add_to_log("info", "se inicio sesion a la base de datos")
            return True, "Conexión exitosa a la base de datos."
        except Error as err:
            self.conn = None
            Logging.add_to_log("error", str(err))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Error: no se pudo conectar a la base de datos."

    def _cerrar(self):
        if self.conn is not None:
            try:
                self.conn.close()
            except Error:
                pass
            self.conn = None
