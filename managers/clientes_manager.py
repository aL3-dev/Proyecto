# managers/clientes_manager.py

from database.conexion import get_connection

def agregar_cliente(nombre, direccion, telefono):
    """Agrega un nuevo cliente a la base de datos"""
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
    """Actualiza los datos de un cliente"""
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