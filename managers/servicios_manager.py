# managers/servicios_manager.py

from database.conexion import get_connection

def agregar_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id):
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