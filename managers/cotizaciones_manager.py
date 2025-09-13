# managers/cotizaciones_manager.py

from database.conexion import get_connection

def agregar_cotizacion(fecha, cliente_id, total):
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
