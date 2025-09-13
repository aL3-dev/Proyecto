# managers/empleados_manager.py

from database.conexion import get_connection

def agregar_empleado(nombre, especialidad, telefono):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, especialidad, telefono)
        VALUES (?, ?, ?)
    """, (nombre, especialidad, telefono))
    conn.commit()
    conn.close()

def listar_empleados():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados")
    empleados = cursor.fetchall()
    conn.close()
    return empleados

def buscar_empleado_por_id(empleado_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados WHERE id = ?", (empleado_id,))
    empleado = cursor.fetchone()
    conn.close()
    return empleado

def actualizar_empleado(empleado_id, nombre, especialidad, telefono):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE empleados
        SET nombre = ?, especialidad = ?, telefono = ?
        WHERE id = ?
    """, (nombre, especialidad, telefono, empleado_id))
    conn.commit()
    conn.close()

def eliminar_empleado(empleado_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM empleados WHERE id = ?", (empleado_id,))
    conn.commit()
    conn.close()
def buscar_empleado_por_especialidad(especialidad):
    """Busca empleados por su especialidad"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM empleados WHERE especialidad = ?", (especialidad,))
    empleados = cursor.fetchall()
    conn.close()
    return empleados