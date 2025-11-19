# managers/repuestos_manager.py

from database.conexion import get_connection
import re

def validar_datos_repuesto(codigo, nombre, precio, cantidad, proveedor):
    """Valida los datos de entrada para un repuesto"""
    errores = []

    if not codigo or len(codigo.strip()) == 0:
        errores.append("El código es obligatorio")
    elif len(codigo) > 50:
        errores.append("El código no puede exceder los 50 caracteres")

    if not nombre or len(nombre.strip()) == 0:
        errores.append("El nombre es obligatorio")
    elif len(nombre) > 100:
        errores.append("El nombre no puede exceder los 100 caracteres")

    try:
        precio = float(precio)
        if precio < 0:
            errores.append("El precio no puede ser negativo")
    except ValueError:
        errores.append("El precio debe ser un número válido")

    try:
        cantidad = int(cantidad)
        if cantidad < 0:
            errores.append("La cantidad no puede ser negativa")
    except ValueError:
        errores.append("La cantidad debe ser un número entero válido")

    if proveedor and len(proveedor) > 100:
        errores.append("El proveedor no puede exceder los 100 caracteres")

    return errores

def agregar_repuesto(codigo, nombre, precio, cantidad, proveedor):
    """Agrega un nuevo repuesto a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_repuesto(codigo, nombre, precio, cantidad, proveedor)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor)
        VALUES (?, ?, ?, ?, ?)
    """, (codigo, nombre, precio, cantidad, proveedor))
    conn.commit()
    conn.close()

def listar_repuestos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM repuestos")
    repuestos = cursor.fetchall()
    conn.close()
    return repuestos

def buscar_repuesto_por_id(repuesto_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM repuestos WHERE id = ?", (repuesto_id,))
    repuesto = cursor.fetchone()
    conn.close()
    return repuesto

def actualizar_repuesto(repuesto_id, codigo, nombre, precio, cantidad, proveedor):
    """Actualiza un repuesto con validación"""
    # Validar datos
    errores = validar_datos_repuesto(codigo, nombre, precio, cantidad, proveedor)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE repuestos
        SET codigo = ?, nombre = ?, precio = ?, cantidad = ?, proveedor = ?
        WHERE id = ?
    """, (codigo, nombre, precio, cantidad, proveedor, repuesto_id))
    conn.commit()
    conn.close()

def eliminar_repuesto(repuesto_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM repuestos WHERE id = ?", (repuesto_id,))
    conn.commit()
    conn.close()

def buscar_repuesto_por_proveedor(proveedor):
    """Busca repuestos por su proveedor"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM repuestos WHERE proveedor = ?", (proveedor,))
    repuestos = cursor.fetchall()
    conn.close()
    return repuestos