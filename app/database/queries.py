from mysql.connector import Error
from utils.logger import Logging
import traceback

class DataBase:
    def __init__(self, conexion):
        self.conexion = conexion

    def crear_tabla_bd(self):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """CREATE TABLE IF NOT EXISTS productos (
                id INT PRIMARY KEY AUTO_INCREMENT,
                nombre VARCHAR(50) NOT NULL,
                descripcion VARCHAR(150),
                cantidad INT NOT NULL,
                precio DECIMAL(10, 2) DEFAULT 00.00 NOT NULL
                );"""
            cursor.execute(sql)
            self.conexion.conn.commit()
            Logging.add_to_log("info", "tabla productos creada con exito")
            return True, "Tabla creada con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al crear la tabla"
        finally:
            if cursor:
                cursor.close()
    
    def crear_tabla_movimientos(self):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """CREATE TABLE IF NOT EXISTS movimientos (
                id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                id_producto INT NOT NULL,
                tipo ENUM('ENTRADA', 'SALIDA') NOT NULL,
                cantidad INT NOT NULL,
                precio DECIMAL(10, 2) DEFAULT 00.00 NOT NULL,
                fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                KEY id_producto (id_producto),
                FOREIGN KEY (id_producto) REFERENCES productos (id)
                ON DELETE CASCADE
                );"""
            cursor.execute(sql)
            self.conexion.conn.commit()
            Logging.add_to_log("info", "se creo la tabla movimientos")
            return True, "Tabla movimientos creada con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al crear la tabla"
        finally:
            if cursor:
                cursor.close()

    def insertar_producto(self, nombre, descripcion, cantidad, precio):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """INSERT INTO productos (nombre, descripcion, cantidad, precio)
                     VALUES (%s, %s, %s, %s)"""
            values = (nombre, descripcion, cantidad, precio)
            cursor.execute(sql, values)
            self.conexion.conn.commit()
            Logging.add_to_log("info", f"se agrego un producto nuevo: {nombre}")
            return True, "Producto agregado con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al guardar el producto"
        finally:
            if cursor:
                cursor.close()

    def buscar_producto(self, id_producto):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """SELECT id, nombre, descripcion, cantidad, precio
                     FROM productos WHERE id = %s"""
            values = (id_producto,)
            cursor.execute(sql, values)
            fila = cursor.fetchone()
            if fila is None:
                return False, f"No se encontro ningun producto con ID {id_producto}."
            return True, f"ID: {fila[0]} | Nombre: {fila[1]} | Descripcion: {fila[2]} | Cantidad: {fila[3]} | Precio: {fila[4]}"
        except Error as e:
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al buscar el producto"
        finally:
            if cursor:
                cursor.close()

    def listar_productos(self):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """SELECT * FROM productos"""
            cursor.execute(sql)
            filas = cursor.fetchall()
            return True, filas
        except Error as e:
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error"
        finally:
            if cursor:
                cursor.close()

    def actualizar_producto(self, id_producto, cantidad, precio):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """UPDATE productos SET cantidad = cantidad + %s, precio = %s WHERE id = %s"""
            cursor.execute(sql, (cantidad, precio, id_producto))
            
            if cursor.rowcount == 0:
                return False, f"No se encontro ningun producto con ID {id_producto}."
            
            sql_mov = """
                        INSERT INTO movimientos (id_producto, tipo, cantidad, precio)
                        VALUES(%s, 'ENTRADA', %s, %s)"""
            cursor.execute(sql_mov, (id_producto, cantidad, precio))
            
            self.conexion.conn.commit()
            Logging.add_to_log("info", f"se actualizo el producto: {id_producto}")
            return True, "Producto actualizado con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al actualizar el producto"
        finally:
            if cursor:
                cursor.close()
                
    def consulta_cantidad(self, id):
        if not self.conexion.disponible():
            return None
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """
            SELECT cantidad FROM productos
            WHERE id = %s
            """
            values = (id,)
            cursor.execute(sql, values)
            cantidad = cursor.fetchone()
            if cantidad:
                return cantidad[0]
            else:
                return None
        except Error as e:
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return None
        finally:
            if cursor:
                cursor.close()

    def listar_movimientos(self):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """SELECT id, id_producto, tipo, cantidad, fecha
                     FROM movimientos ORDER BY fecha DESC"""
            cursor.execute(sql)
            filas = cursor.fetchall()
            return True, filas
        except Error as e:
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al listar movimientos"
        finally:
            if cursor:
                cursor.close()

    def registrar_salida_pro(self, id, cantidad, precio):
        if not self.conexion.disponible():
            return False, "Error: No hay conexion con la base de datos."
        cursor = None
        try: 
            cursor = self.conexion.conn.cursor()
            sql = """
            UPDATE productos SET cantidad = cantidad - %s, precio = %s
            WHERE id = %s AND cantidad >= %s
            """
            cursor.execute(sql, (cantidad, precio, id, cantidad))
            if cursor.rowcount == 0:
                self.conexion.conn.rollback()
                cursor.execute("""SELECT id FROM productos WHERE id = %s""", (id,))
                if cursor.fetchone() is None:
                    return False, f"No se encontro ningun producto con ID {id}."
                return False, "Error la cantidad es mayor a la actual."

            sql_mov = """
            INSERT INTO movimientos (id_producto, tipo, cantidad, precio)
            VALUES(%s, 'SALIDA', %s, %s)"""
            cursor.execute(sql_mov, (id, cantidad, precio))
            self.conexion.conn.commit()
            Logging.add_to_log("info", f"se registro una salida del producto: {id}")
            return True, "salida marcada con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al registrar la salida"
        finally:
            if cursor:
                cursor.close()
            
        
    def eliminar_producto(self, id_producto):
        if not self.conexion.disponible():
            return False, "Error: no hay conexion con la base de datos."
        cursor = None
        try:
            cursor = self.conexion.conn.cursor()
            sql = """DELETE FROM productos WHERE id = %s"""
            cursor.execute(sql, (id_producto,))
            self.conexion.conn.commit()
            if cursor.rowcount == 0:
                return False, f"No se encontro ningun producto con ID {id_producto}."
            Logging.add_to_log("info", f"se elimino el producto: {id_producto}")
            return True, "Producto eliminado con exito."
        except Error as e:
            if self.conexion.conn:
                self.conexion.conn.rollback()
            Logging.add_to_log("error", str(e))
            Logging.add_to_log("error", traceback.format_exc())
            return False, "Ocurrio un error al eliminar el producto"
        finally:
            if cursor:
                cursor.close()
