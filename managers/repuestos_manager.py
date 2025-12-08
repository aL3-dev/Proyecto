# managers/repuestos_manager.py

from database.conexion import get_connection
from validaciones.validador_repuesto import ValidadorRepuesto


def agregar_repuesto(codigo, nombre, precio, cantidad, proveedor):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor)
        VALUES (?, ?, ?, ?, ?)
    """, (codigo, nombre, precio, cantidad, proveedor))
    conn.commit()
    conn.close()


def agregar_repuesto_validado(codigo, nombre, precio, cantidad, proveedor):
    """Agrega un nuevo repuesto a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorRepuesto()
    datos_repuesto = {
        'codigo': codigo,
        'nombre': nombre,
        'precio': precio,
        'cantidad': cantidad,
        'proveedor': proveedor
    }
    
    resultado_validacion = validador.validar_repuesto(datos_repuesto)
    
    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")
    
    # Insertar el repuesto en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor)
        VALUES (?, ?, ?, ?, ?)
    """, (codigo, nombre, precio, cantidad, proveedor))
    conn.commit()
    conn.close()
    
    return cursor.lastrowid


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
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE repuestos
        SET codigo = ?, nombre = ?, precio = ?, cantidad = ?, proveedor = ?
        WHERE id = ?
    """, (codigo, nombre, precio, cantidad, proveedor, repuesto_id))
    conn.commit()
    conn.close()


def actualizar_repuesto_validado(repuesto_id, codigo, nombre, precio, cantidad, proveedor):
    """Actualiza un repuesto con validación"""
    # Validar los datos
    validador = ValidadorRepuesto()
    datos_repuesto = {
        'codigo': codigo,
        'nombre': nombre,
        'precio': precio,
        'cantidad': cantidad,
        'proveedor': proveedor
    }
    
    resultado_validacion = validador.validar_repuesto(datos_repuesto)
    
    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")
    
    # Actualizar el repuesto en la base de datos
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