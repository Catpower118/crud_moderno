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
- pytest (solo para correr los tests)

## Instalacion
```bash
git clone https://github.com/catpower118/CRUD_moderno
cd CRUD_moderno
pip install -r requirements.txt
```

## Configuracion MySQL

La aplicación pide **host, usuario, contraseña y base de datos** en la
pantalla de inicio de sesión, así que además de la base hay que crear
el usuario:

```sql
CREATE DATABASE nombre_bd;

CREATE USER 'usuario'@'localhost' IDENTIFIED BY 'contrasena';
GRANT ALL PRIVILEGES ON nombre_bd.* TO 'usuario'@'localhost';
FLUSH PRIVILEGES;
```

Luego se ingresan esos mismos datos en el login de la app.

## Ejecucion
```bash
cd app
python main.py
```

## Entornos

Hay dos formas de correr el proyecto y conviene no mezclarlas:

- **La aplicación**: se corre en el venv `crud/`, que es con el que se
  empaquetó el `.exe` de `dist/`. Es el que cumple `requirements.txt`
  (flet 1.1.2, mysql-connector-python 26.10.0).
  ```bash
  crud\Scripts\activate
  cd app
  python main.py
  ```
  (hay que correrlo desde dentro de `app/`: los assets y el icono de
  la ventana se resuelven respecto al directorio de trabajo)
- **Los tests**: corren en cualquier entorno con `pytest` instalado
  (no necesitan MySQL ni flet).
  ```bash
  python -m pytest
  ```

Ojo: el Python global tiene flet 0.86.5 y mysql-connector 9.7.0 (no
coinciden con `requirements.txt`). Si instalas `-r requirements.txt`
ahí, vas a cambiar esas versiones.

## Licencia

[MIT license](LICENSE)

