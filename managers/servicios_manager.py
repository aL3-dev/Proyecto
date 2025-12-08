# managers/servicios_manager.py

from database.conexion import get_connection
from validaciones.validador_servicio import ValidadorServicio


def agregar_servicio(descripcion, costo, fecha, vehiculo_placa, empleado_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO servicios (descripcion, costo, fecha, vehiculo_placa, empleado_id)
        VALUES (?, ?, ?, ?, ?)
    """, (descripcion, costo, fecha, vehiculo_placa, empleado_id))
    servicio_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return servicio_id


def agregar_servicio_validado(descripcion, costo, fecha, vehiculo_placa, empleado_id):
    """Agrega un nuevo servicio a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorServicio()
    datos_servicio = {
        'descripcion': descripcion,
        'costo': costo,
        'fecha': fecha,
        'vehiculo_placa': vehiculo_placa,
        'empleado_id': empleado_id
    }

    resultado_validacion = validador.validar_servicio(datos_servicio)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Insertar el servicio en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO servicios (descripcion, costo, fecha, vehiculo_placa, empleado_id)
        VALUES (?, ?, ?, ?, ?)
    """, (descripcion, costo, fecha, vehiculo_placa, empleado_id))
    conn.commit()
    conn.close()

    return cursor.lastrowid


def listar_servicios():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM servicios")
    servicios = cursor.fetchall()
    conn.close()
    return servicios


def buscar_servicio_por_id(servicio_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM servicios WHERE id = ?", (servicio_id,))
    servicio = cursor.fetchone()
    conn.close()
    return servicio


def actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_placa, empleado_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE servicios
        SET descripcion = ?, costo = ?, fecha = ?, vehiculo_placa = ?, empleado_id = ?
        WHERE id = ?
    """, (descripcion, costo, fecha, vehiculo_placa, empleado_id, servicio_id))
    conn.commit()
    conn.close()


def actualizar_servicio_validado(servicio_id, descripcion, costo, fecha, vehiculo_placa, empleado_id):
    """Actualiza un servicio con validación"""
    # Validar los datos
    validador = ValidadorServicio()
    datos_servicio = {
        'descripcion': descripcion,
        'costo': costo,
        'fecha': fecha,
        'vehiculo_placa': vehiculo_placa,
        'empleado_id': empleado_id
    }

    resultado_validacion = validador.validar_servicio(datos_servicio)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Actualizar el servicio en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE servicios
        SET descripcion = ?, costo = ?, fecha = ?, vehiculo_placa = ?, empleado_id = ?
        WHERE id = ?
    """, (descripcion, costo, fecha, vehiculo_placa, empleado_id, servicio_id))
    conn.commit()
    conn.close()


def eliminar_servicio(servicio_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM servicios WHERE id = ?", (servicio_id,))
    conn.commit()
    conn.close()