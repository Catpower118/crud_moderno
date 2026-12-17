from components.logica import Logica


def test_campos_vacios_rechazados():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("", "", "", "")
    assert exito is False
    assert "obligatorios" in mensaje


def test_cantidad_negativa_rechazada():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("Teclado", "Mecanico gamer", "-5", "100")
    assert exito is False
    assert "positivo" in mensaje


def test_precio_no_numerico_rechazado():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("Teclado", "Mecanico gamer", "5", "cien")
    assert exito is False
    assert "numeros validos" in mensaje


def test_nombre_con_caracteres_prohibidos_rechazado():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("Teclado!", "Mecanico gamer", "5", "100")
    assert exito is False
    assert "solo debe contener" in mensaje


def test_datos_validos_pasan_validacion():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("Teclado", "Mecanico gamer", "5", "250.50")
    assert exito is False
    assert "conexion" in mensaje


def test_nombre_largo_rechazado():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("A" * 51, "Mecanico", "5", "100")
    assert exito is False
    assert "50 caracteres" in mensaje


def test_descripcion_larga_rechazada():
    logica = Logica()
    exito, mensaje = logica.guardar_producto("Teclado", "B" * 151, "5", "100")
    assert exito is False
    assert "150 caracteres" in mensaje
