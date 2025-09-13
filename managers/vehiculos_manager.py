# managers/vehiculos_manager.py

from database.conexion import get_connection

def agregar_vehiculo(placa, marca, modelo, anio, cliente_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id)
        VALUES (?, ?, ?, ?, ?)
    """, (placa, marca, modelo, anio, cliente_id))
    conn.commit()
    conn.close()

def listar_vehiculos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehiculos")
    vehiculos = cursor.fetchall()
    conn.close()
    return vehiculos

def buscar_vehiculo_por_id(vehiculo_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehiculos WHERE id = ?", (vehiculo_id,))
    vehiculo = cursor.fetchone()
    conn.close()
    return vehiculo
def buscar_vehiculos_por_cliente(cliente_id):
    """Busca vehículos pertenecientes a un cliente específico"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehiculos WHERE cliente_id = ?", (cliente_id,))
    vehiculos = cursor.fetchall()
    conn.close()
    return vehiculos

def actualizar_vehiculo(vehiculo_id, placa, marca, modelo, anio, cliente_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE vehiculos
        SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ?
        WHERE id = ?
    """, (placa, marca, modelo, anio, cliente_id, vehiculo_id))
    conn.commit()
    conn.close()

def eliminar_vehiculo(vehiculo_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vehiculos WHERE id = ?", (vehiculo_id,))
    conn.commit()
    conn.close()

