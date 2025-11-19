# managers/servicios_manager.py

from database.conexion import get_connection
import re
from datetime import datetime

def validar_datos_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id):
    """Valida los datos de entrada para un servicio"""
    errores = []

    if not descripcion or len(descripcion.strip()) == 0:
        errores.append("La descripción es obligatoria")
    elif len(descripcion) > 200:
        errores.append("La descripción no puede exceder los 200 caracteres")

    try:
        costo = float(costo)
        if costo < 0:
            errores.append("El costo no puede ser negativo")
    except ValueError:
        errores.append("El costo debe ser un número válido")

    # Validar formato de fecha
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
    except ValueError:
        errores.append("La fecha debe tener el formato YYYY-MM-DD")

    try:
        vehiculo_id = int(vehiculo_id)
        if vehiculo_id <= 0:
            errores.append("El ID del vehículo debe ser un número positivo")
    except ValueError:
        errores.append("El ID del vehículo debe ser un número válido")

    try:
        empleado_id = int(empleado_id)
        if empleado_id <= 0:
            errores.append("El ID del empleado debe ser un número positivo")
    except ValueError:
        errores.append("El ID del empleado debe ser un número válido")

    return errores

def agregar_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id):
    """Agrega un nuevo servicio a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO servicios (descripcion, costo, fecha, vehiculo_id, empleado_id)
        VALUES (?, ?, ?, ?, ?)
    """, (descripcion, costo, fecha, vehiculo_id, empleado_id))
    conn.commit()
    conn.close()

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

def actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_id, empleado_id):
    """Actualiza un servicio con validación"""
    # Validar datos
    errores = validar_datos_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE servicios
        SET descripcion = ?, costo = ?, fecha = ?, vehiculo_id = ?, empleado_id = ?
        WHERE id = ?
    """, (descripcion, costo, fecha, vehiculo_id, empleado_id, servicio_id))
    conn.commit()
    conn.close()

def eliminar_servicio(servicio_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM servicios WHERE id = ?", (servicio_id,))
    conn.commit()
    conn.close()

def buscar_servicios_por_fecha(fecha):
    """Busca servicios realizados en una fecha específica"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM servicios WHERE fecha = ?", (fecha,))
    servicios = cursor.fetchall()
    conn.close()
    return servicios