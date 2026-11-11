


class Logica:
    def __init__(self):
        pass 
    
    def guardar_producto(self, producto, descripcion, cantidad, precio):
        if not producto or not descripcion or not cantidad or not precio:
            return False, "Error: Todos los campos son obligatorios."