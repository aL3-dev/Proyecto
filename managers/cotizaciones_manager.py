# managers/cotizaciones_manager.py

from database.conexion import get_connection
from validaciones.validador_cotizacion import ValidadorCotizacion


def agregar_cotizacion(fecha, cliente_id, total):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO cotizaciones (fecha, cliente_id, total)
        VALUES (?, ?, ?)
    """, (fecha, cliente_id, total))
    conn.commit()
    conn.close()


def agregar_cotizacion_validada(fecha, cliente_id, total):
    """Agrega una nueva cotización a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorCotizacion()
    datos_cotizacion = {
        'fecha': fecha,
        'cliente_id': cliente_id,
        'total': total
    }
    
    resultado_validacion = validador.validar_cotizacion(datos_cotizacion)
    
    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")
    
    # Insertar la cotización en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO cotizaciones (fecha, cliente_id, total)
        VALUES (?, ?, ?)
    """, (fecha, cliente_id, total))
    conn.commit()
    conn.close()
    
    return cursor.lastrowid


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


def actualizar_cotizacion_validada(cotizacion_id, fecha, cliente_id, total):
    """Actualiza una cotización con validación"""
    # Validar los datos
    validador = ValidadorCotizacion()
    datos_cotizacion = {
        'fecha': fecha,
        'cliente_id': cliente_id,
        'total': total
    }
    
    resultado_validacion = validador.validar_cotizacion(datos_cotizacion)
    
    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")
    
    # Actualizar la cotización en la base de datos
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