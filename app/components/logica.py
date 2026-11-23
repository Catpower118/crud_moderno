import re
from database.queries import DataBase
from config.conexion import Conexion

class Logica:
    def __init__(self):
        self.conexion = Conexion()
        self.db = DataBase(self.conexion)

    def guardar_producto(self, producto, descripcion, cantidad, precio):
        if not producto or not descripcion or not cantidad or not precio:
            return False, "Error: Todos los campos son obligatorios."

        if precio.count(".") > 1:
            return False, "Error: El precio no debe contener mas de un (.) decimal."

        if not re.search(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]", producto):
            return False, "Error: El nombre debe contener al menos una letra."

        if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ0-9 ]+", producto):
            return False, "Error: El nombre solo debe contener letras, numeros y espacios."

        if not re.search(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]", descripcion):
            return False, "Error: La descripcion debe contener al menos una letra."

        if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ0-9 .,;-]+", descripcion):
            return False, "Error: La descripcion contiene caracteres no permitidos."

        try:
            cantidad_int = int(cantidad)
            precio_float = float(precio)
        except ValueError:
            return False, "Error: La cantidad y el precio deben ser numeros validos."

        if cantidad_int <= 0:
            return False, "Error: La cantidad debe ser un numero positivo."

        if precio_float <= 0:
            return False, "Error: El precio debe ser un numero positivo."

        return self.db.insertar_producto(producto, descripcion, cantidad_int, precio_float)

    def buscar_producto(self, id_producto):
        if not id_producto:
            return False, "Error: El ID del producto es obligatorio."
        try:
            id_int = int(id_producto)
        except ValueError:
            return False, "Error: El ID del producto debe ser un numero valido."
        return self.db.buscar_producto(id_int)

    def listar_productos(self):
        return self.db.listar_productos()

    def sesion(self, host, usuario, contrasena, database):
        if not host or not usuario or not contrasena or not database:
            return False, "Error: Todos los campos son obligatorios."

        return self.db.conexion.connection(host, usuario, contrasena, database)

    def actualizar_producto(self, id, cantidad, precio):
        if not id or not cantidad or not precio:
            return False, "Error todos los campos son obligatorios"

        try:
            id_int = int(id)
            cantidad_int = int(cantidad)
            precio_float = float(precio)
        except ValueError:
            return False, "Error: El ID, la cantidad y el precio deben ser numeros validos."

        if cantidad_int <= 0:
            return False, "Error: La cantidad debe ser un numero positivo."

        if precio_float <= 0:
            return False, "Error: El precio debe ser un numero positivo."
       
        return self.db.actualizar_producto(id_int, cantidad_int, precio_float)
    
    def registrar_salida(self, id, cantidad, precio):
        if not id or not cantidad or not precio:
            return False, "Error todos los campos son obligatorios"
        
        try:
            id_int = int(id)
            cantidad_int = int(cantidad)
            precio_int = float(precio)
        except ValueError:
            return False, "Error: El ID, la cantidad y el precio deben ser numeros validos."
        
        if cantidad_int <= 0:
            return False, "Error: La cantidad debe ser un numero valido."
        
        if precio_int <= 0:
            return False, "Error: El precio debe ser un numero valido."
        
        stock_actual = self.cantidad_mayor(id_int)
        if stock_actual is None:
            return False, f"No se encontro ningun producto con ID {id_int}."
        if cantidad_int > stock_actual:
            return False, "Error la cantidad es mayor a la actual."

        return self.db.registrar_salida_pro(id_int, cantidad_int, precio_int)
            
    def eliminar_producto(self, id_producto):
        if not id_producto:
            return False, "Error: El ID del producto es obligatorio."
        try:
            id_int = int(id_producto)
        except ValueError:
            return False, "Error: El ID del producto debe ser un numero valido."
        return self.db.eliminar_producto(id_int)

    def crear_tabla_lg(self):
        return self.db.crear_tabla_bd()
    
    def crear_tabla_movimientos(self):
        return self.db.crear_tabla_movimientos()
    
    def cantidad_mayor(self, id):
        return self.db.consulta_cantidad(id)

    def listar_movimientos(self):
        return self.db.listar_movimientos()
