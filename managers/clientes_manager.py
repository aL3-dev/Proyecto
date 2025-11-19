# managers/clientes_manager.py

from database.conexion import get_connection
import re

def validar_datos_cliente(nombre, direccion, telefono):
    """Valida los datos de entrada para un cliente"""
    errores = []

    if not nombre or len(nombre.strip()) == 0:
        errores.append("El nombre es obligatorio")
    elif len(nombre) > 100:
        errores.append("El nombre no puede exceder los 100 caracteres")

    if telefono:
        # Validar que el teléfono contenga solo dígitos y caracteres permitidos
        telefono_limpio = re.sub(r'[^\d\s\-\+\(\)]', '', telefono)
        if telefono_limpio != telefono:
            errores.append("El teléfono contiene caracteres no válidos")
        elif len(telefono_limpio) > 20:
            errores.append("El teléfono no puede exceder los 20 caracteres")

    if direccion and len(direccion) > 200:
        errores.append("La dirección no puede exceder los 200 caracteres")

    return errores

def agregar_cliente(nombre, direccion, telefono):
    """Agrega un nuevo cliente a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_cliente(nombre, direccion, telefono)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, direccion, telefono) VALUES (?, ?, ?)",
        (nombre, direccion, telefono)
    )
    conn.commit()
    conn.close()

def listar_clientes():
    """Devuelve todos los clientes"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    conn.close()
    return clientes

def buscar_cliente_por_id(cliente_id):
    """Busca un cliente por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,))
    cliente = cursor.fetchone()
    conn.close()
    return cliente

def buscar_cliente_por_nombre(nombre):
    """Busca clientes por su nombre"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE nombre LIKE ?", ('%' + nombre + '%',))
    clientes = cursor.fetchall()
    conn.close()
    return clientes

def actualizar_cliente(cliente_id, nombre, direccion, telefono):
    """Actualiza los datos de un cliente con validación"""
    # Validar datos
    errores = validar_datos_cliente(nombre, direccion, telefono)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nombre = ?, direccion = ?, telefono = ?
        WHERE id = ?
    """, (nombre, direccion, telefono, cliente_id))
    conn.commit()
    conn.close()

def eliminar_cliente(cliente_id):
    """Elimina un cliente por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conn.commit()
    conn.close()