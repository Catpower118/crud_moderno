from unittest.mock import MagicMock

from mysql.connector import Error

from database.queries import DataBase


def make_db(disponible=True):
    conexion = MagicMock()
    conexion.disponible.return_value = disponible
    return DataBase(conexion), conexion


def cursor_of(conexion):
    return conexion.conn.cursor.return_value


def programar_rowcounts(cursor, valores):
    it = iter(valores)
    ultimo = None

    def _execute(*args, **kwargs):
        nonlocal ultimo
        ultimo = next(it, ultimo)
        cursor.rowcount = ultimo

    cursor.execute.side_effect = _execute


# --- sin conexion ---------------------------------------------------------


def test_sin_conexion_rechaza_escrituras():
    db, conexion = make_db(disponible=False)
    for metodo, args in [
        (db.insertar_producto, ("Teclado", "Mec", 5, 100)),
        (db.actualizar_producto, (1, 5, 100)),
        (db.registrar_salida_pro, (1, 5, 100)),
        (db.eliminar_producto, (1,)),
        (db.crear_tabla_bd, ()),
    ]:
        exito, mensaje = metodo(*args)
        assert exito is False
        assert "conexion" in mensaje.lower()
    conexion.conn.cursor.assert_not_called()


def test_sin_conexion_rechaza_lecturas():
    db, _ = make_db(disponible=False)
    for metodo, args in [
        (db.listar_productos, ()),
        (db.listar_movimientos, ()),
        (db.buscar_producto, (1,)),
    ]:
        exito, mensaje = metodo(*args)
        assert exito is False
        assert "conexion" in mensaje.lower()
    assert db.consulta_cantidad(1) is None


# --- insertar -------------------------------------------------------------


def test_insertar_producto_ok():
    db, conexion = make_db()
    exito, mensaje = db.insertar_producto("Teclado", "Mecanico", 5, 100.0)
    assert exito is True
    assert "exito" in mensaje.lower()
    conexion.conn.commit.assert_called_once()
    cursor_of(conexion).execute.assert_called_once()
    args, _ = cursor_of(conexion).execute.call_args
    assert "INSERT INTO productos" in args[0]
    assert args[1] == ("Teclado", "Mecanico", 5, 100.0)


def test_insertar_producto_error_hace_rollback():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("duplicate entry")
    exito, mensaje = db.insertar_producto("Teclado", "Mecanico", 5, 100.0)
    assert exito is False
    assert "error" in mensaje.lower()
    conexion.conn.rollback.assert_called_once()
    conexion.conn.commit.assert_not_called()


# --- buscar ---------------------------------------------------------------


def test_buscar_producto_encontrado():
    db, conexion = make_db()
    cursor_of(conexion).fetchone.return_value = (1, "Teclado", "Mecanico", 5, 100.0)
    exito, mensaje = db.buscar_producto(1)
    assert exito is True
    assert "Teclado" in mensaje
    assert "100" in mensaje


def test_buscar_producto_no_encontrado():
    db, conexion = make_db()
    cursor_of(conexion).fetchone.return_value = None
    exito, mensaje = db.buscar_producto(99)
    assert exito is False
    assert "99" in mensaje
    conexion.conn.commit.assert_not_called()


def test_buscar_producto_error():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    exito, mensaje = db.buscar_producto(1)
    assert exito is False
    assert "error" in mensaje.lower()


# --- listar ---------------------------------------------------------------


def test_listar_productos_ok():
    db, conexion = make_db()
    filas = [(1, "Teclado", "Mec", 5, 100.0)]
    cursor_of(conexion).fetchall.return_value = filas
    exito, resultado = db.listar_productos()
    assert exito is True
    assert resultado == filas


def test_listar_productos_error():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    exito, mensaje = db.listar_productos()
    assert exito is False
    assert "error" in mensaje.lower()


def test_listar_movimientos_ok():
    db, conexion = make_db()
    filas = [(1, 1, "SALIDA", 2, "2026-12-14")]
    cursor_of(conexion).fetchall.return_value = filas
    exito, resultado = db.listar_movimientos()
    assert exito is True
    assert resultado == filas


# --- actualizar ------------------------------------------------------------


def test_actualizar_producto_ok():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [1])
    exito, mensaje = db.actualizar_producto(1, 5, 100.0)
    assert exito is True
    assert "exito" in mensaje.lower()
    assert cursor.execute.call_count == 2
    assert "UPDATE productos" in cursor.execute.call_args_list[0][0][0]
    assert "INSERT INTO movimientos" in cursor.execute.call_args_list[1][0][0]
    conexion.conn.commit.assert_called_once()
    conexion.conn.rollback.assert_not_called()


def test_actualizar_producto_no_existe():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [0])
    exito, mensaje = db.actualizar_producto(99, 5, 100.0)
    assert exito is False
    assert "99" in mensaje
    assert cursor.execute.call_count == 1
    conexion.conn.commit.assert_not_called()


def test_actualizar_producto_error_hace_rollback():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    exito, mensaje = db.actualizar_producto(1, 5, 100.0)
    assert exito is False
    conexion.conn.rollback.assert_called_once()
    conexion.conn.commit.assert_not_called()


# --- registrar salida ------------------------------------------------------


def test_registrar_salida_ok():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [1])
    exito, mensaje = db.registrar_salida_pro(1, 3, 100.0)
    assert exito is True
    assert "exito" in mensaje.lower()
    assert cursor.execute.call_count == 2
    assert "cantidad >= %s" in cursor.execute.call_args_list[0][0][0]
    conexion.conn.commit.assert_called_once()


def test_registrar_salida_stock_insuficiente():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [0])
    cursor.fetchone.return_value = (1,)
    exito, mensaje = db.registrar_salida_pro(1, 999, 100.0)
    assert exito is False
    assert "mayor" in mensaje.lower()
    conexion.conn.rollback.assert_called_once()
    conexion.conn.commit.assert_not_called()


def test_registrar_salida_producto_inexistente():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [0])
    cursor.fetchone.return_value = None
    exito, mensaje = db.registrar_salida_pro(99, 1, 100.0)
    assert exito is False
    assert "99" in mensaje
    conexion.conn.rollback.assert_called_once()
    conexion.conn.commit.assert_not_called()


def test_registrar_salida_error_hace_rollback():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    exito, mensaje = db.registrar_salida_pro(1, 3, 100.0)
    assert exito is False
    conexion.conn.rollback.assert_called_once()
    conexion.conn.commit.assert_not_called()


# --- eliminar --------------------------------------------------------------


def test_eliminar_producto_ok():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [1])
    exito, mensaje = db.eliminar_producto(1)
    assert exito is True
    assert "exito" in mensaje.lower()
    conexion.conn.commit.assert_called_once()


def test_eliminar_producto_no_existe():
    db, conexion = make_db()
    cursor = cursor_of(conexion)
    programar_rowcounts(cursor, [0])
    exito, mensaje = db.eliminar_producto(99)
    assert exito is False
    assert "99" in mensaje


def test_eliminar_producto_error_hace_rollback():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    exito, mensaje = db.eliminar_producto(1)
    assert exito is False
    conexion.conn.rollback.assert_called_once()


# --- consulta_cantidad ------------------------------------------------------


def test_consulta_cantidad_ok():
    db, _ = make_db()
    cursor_of(db.conexion).fetchone.return_value = (7,)
    assert db.consulta_cantidad(1) == 7


def test_consulta_cantidad_no_existe():
    db, _ = make_db()
    cursor_of(db.conexion).fetchone.return_value = None
    assert db.consulta_cantidad(99) is None


def test_consulta_cantidad_error():
    db, conexion = make_db()
    cursor_of(conexion).execute.side_effect = Error("boom")
    assert db.consulta_cantidad(1) is None


# --- tablas ----------------------------------------------------------------


def test_crear_tablas_ok():
    db, conexion = make_db()
    exito, mensaje = db.crear_tabla_bd()
    assert exito is True
    assert "exito" in mensaje.lower()
    exito, mensaje = db.crear_tabla_movimientos()
    assert exito is True
    assert conexion.conn.commit.call_count == 2
