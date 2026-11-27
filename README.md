# CRUD moderno 
Este es un pequeño proyecto desarrollado en python, flet y MySQL con la finalidad de administrar un pequeño sistema de inventarios (CRUD) este sistema nos permite conectarnos a una base de datos y crear las respectivas tablas asi como dar de alta a productos nuevos, leerlos, actualizarlos y eliminarlos así como ver su registro y movimientos de estos mismos. 

## Caracteristicas
- Interfaz moderna e intuitiva
- Registros y validacion de productos
- Tabla intuitiva y facil de leer
- Arquitectura de capas
- Gestion de registros y movimientos con logging

## Requisitos
- Python 3.10+
- MySQL 8.0+
- [Flet](https://flet.dev/)
- mysql-connector-python
- logging
- traceback

## Instalacion
```bash
git clone https://github.com/catpower118/CRUD_moderno
cd CRUD_moderno
pip install -r requirements.txt
```

## Configuracion MySQL
```sql
CREATE DATABASE nombre_bd;
```

## Ejecucion
```bash
cd app
python main.py
```

## Licencia

[MIT license](LICENSE)

