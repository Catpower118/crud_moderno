# Progreso de auditoría — CRUD_moderno

> Última sesión: 2026-12-14
> Continuar desde aquí: tarea pendiente #1 — `buscar_producto` devuelve
> string formateado (`queries.py:103`); cambiar a datos crudos y que la
> vista maquete. Afecta `queries.py`, `logica.py`,
> `buscar_producto_vista` y un test de `test_queries.py`.

## Calificación original: 7.0 / 10

## Completado ✅

### 1. Rollback en transacciones (queries.py)
Agregado `rollback()` en los `except` de los 5 métodos de escritura:
- `crear_tabla_bd`, `crear_tabla_movimientos`, `insertar_producto`,
  `actualizar_producto` (el crítico: UPDATE + INSERT sin rollback),
  `eliminar_producto`
- (`registrar_salida_pro` ya lo tenía)

### 2. Stock atómico contra carrera (queries.py + logica.py)
- `registrar_salida_pro` ahora usa:
  `UPDATE ... WHERE id = %s AND cantidad >= %s`
- Si `rowcount == 0`: rollback + SELECT para distinguir
  "no existe" vs "stock insuficiente" (mismos mensajes)
- Eliminado el chequeo previo no atómico (`cantidad_mayor`) de
  `logica.registrar_salida` — ahora la BD es el único dueño de la regla

### 3. Reconexión automática (conexion.py + queries.py)
- `Conexion` guarda `_credenciales` en memoria (nunca a archivo)
- `connection()` cierra la conexión anterior antes de abrir otra
- Nuevo `disponible()`: `is_connected()` → si murió, reconecta sola
  (logs: "conexion perdida..." / "conexion restablecida")
- Guardas de `queries.py` cambiadas de `conn is None` → `disponible()`

### 4. Tests (nuevos)
- `pytest` instalado (9.2.0)
- `tests/conftest.py` — mete `app/` al sys.path
- `tests/test_logica.py` — 5 tests de validación de `Logica`
  (sin MySQL; el 5º comprueba que datos válidos llegan a la capa BD)
- Correr con: `python -m pytest`
- Estado: **5 passed**

### 5. Tests de `DataBase` (mocks, sin MySQL)
- `tests/test_queries.py` — 24 tests con `unittest.mock`:
  - sin conexión (escrituras/lecturas rechazadas)
  - insertar / buscar / listar / actualizar / salida / eliminar / tablas
  - rollback en cada `except`, `commit` solo en éxito
  - `rowcount == 0` → "no existe" vs "stock insuficiente"
- Estado: **29 passed** (5 logica + 24 queries)

### 6. Confirmación antes de eliminar (interfaz.py)
- Botón "Eliminar" ahora abre `dialogo_eliminar` (AlertDialog con
  Cancelar/Eliminar) en vez de borrar de una
- El mensaje muestra el **ID** del producto a borrar
- `confirmar_eliminar`: cierra el diálogo de confirmación **antes** de
  ejecutar (Flet 1.1.2 apila diálogos; si no, quedaba uno debajo)
- Estado: probado en la UI; **29 passed**

## Cerrados / descartados 🗑️

- **Refresh de tablas en la UI** — verificado manualmente el 2026-12-14
  (insertar, actualizar y salida): las tablas siempre muestran datos
  frescos. Motivo: `tab_buscar_vista` reconstruye las tablas en cada
  navegación (`tabla_buscar()` → `cargar_productos_tabla()` y
  `tabla_movimientos()` → `cargar_movimientos_tabla()`), y las vistas
  Crear/Actualizar/Eliminar no muestran tablas. No se reproduce.
- **Dividir `interfaz.py`** — descartado por decisión del autor
  (2026-12-14): el archivo se queda como está; la separación en módulos
  se hará desde cero en un próximo programa.

## Tareas pendientes ⏳ (en orden sugerido)

1. **`buscar_producto` devuelve string formateado** (`queries.py:97`) —
   la capa de datos no debe maquetar
2. **Semántica de "Actualizar"** — `cantidad = cantidad + %s` suma
   stock pero el formulario dice "Cantidad del producto" (¿incremento
   o valor final?)
3. **Validación de largo/duplicados** — `VARCHAR(50)` y nombre único
   no se validan en `Logica`; el error llega crudo de MySQL
4. **Repo sucio** — `__pycache__`, `build/`, `dist/`, `app/build/`,
   `app/utils/logs/app.log`; `git init` + limpiar rastreados;
   `.gitignore` ignora `*.spec` pero `CRUD_moderno.spec` está rastreado
5. **Lint/format** — `ruff check .` + `ruff format .` + type hints
6. **Typos** — `salida_cantida`, "acutalizar", mensajes sin `:` uniforme
7. **Logger** — recrea handler en cada llamada; `cls.__set_logger(cls)` raro
8. **README** — lista stdlib como requisitos; falta crear usuario MySQL
9. **Ojo**: hay `flet-0.86.5` instalado globalmente pero
   `requirements.txt` pide `flet==1.1.2`

## Notas técnicas
- Arquitectura: `main → view → components/logica → database → config`
- Patrón de retorno uniforme: `(exito, mensaje)` en toda la app
- Credenciales solo en memoria, nunca en archivo
