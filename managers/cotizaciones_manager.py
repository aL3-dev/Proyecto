# managers/cotizaciones_manager.py

from database.conexion import get_connection
import re
from datetime import datetime

def validar_datos_cotizacion(fecha, cliente_id, total):
    """Valida los datos de entrada para una cotización"""
    errores = []

    # Validar formato de fecha
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
    except ValueError:
        errores.append("La fecha debe tener el formato YYYY-MM-DD")

    try:
        cliente_id = int(cliente_id)
        if cliente_id <= 0:
            errores.append("El ID del cliente debe ser un número positivo")
    except ValueError:
        errores.append("El ID del cliente debe ser un número válido")

    try:
        total = float(total)
        if total < 0:
            errores.append("El total no puede ser negativo")
    except ValueError:
        errores.append("El total debe ser un número válido")

    return errores

def agregar_cotizacion(fecha, cliente_id, total):
    """Agrega una nueva cotización a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_cotizacion(fecha, cliente_id, total)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO cotizaciones (fecha, cliente_id, total)
        VALUES (?, ?, ?)
    """, (fecha, cliente_id, total))
    conn.commit()
    conn.close()

def listar_cotizaciones():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cotizaciones")
    cotizaciones = cursor.fetchall()
    conn.close()
    return cotizaciones

def buscar_cotizacion_por_id(cotizacion_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cotizaciones WHERE id = ?", (cotizacion_id,))
    cotizacion = cursor.fetchone()
    conn.close()
    return cotizacion

def actualizar_cotizacion(cotizacion_id, fecha, cliente_id, total):
    """Actualiza una cotización con validación"""
    # Validar datos
    errores = validar_datos_cotizacion(fecha, cliente_id, total)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE cotizaciones
        SET fecha = ?, cliente_id = ?, total = ?
        WHERE id = ?
    """, (fecha, cliente_id, total, cotizacion_id))
    conn.commit()
    conn.close()

def eliminar_cotizacion(cotizacion_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cotizaciones WHERE id = ?", (cotizacion_id,))
    conn.commit()
    conn.close()

def buscar_cotizaciones_por_cliente(cliente_id):
    """Busca cotizaciones realizadas a un cliente específico"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM cotizaciones WHERE cliente_id = ?", (cliente_id,))
    cotizaciones = cursor.fetchall()
    conn.close()
    return cotizaciones
