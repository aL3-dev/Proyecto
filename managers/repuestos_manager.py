# managers/repuestos_manager.py

from database.conexion import get_connection

def agregar_repuesto(codigo, nombre, precio, cantidad, proveedor):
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