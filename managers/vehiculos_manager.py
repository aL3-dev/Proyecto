# managers/vehiculos_manager.py

from database.conexion import get_connection
from validaciones.validador_vehiculo import ValidadorVehiculo


def agregar_vehiculo(placa, marca, modelo, anio, cliente_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id)
        VALUES (?, ?, ?, ?, ?)
    """, (placa, marca, modelo, anio, cliente_id))
    conn.commit()
    conn.close()


def agregar_vehiculo_validado(placa, marca, modelo, anio, cliente_id):
    """Agrega un nuevo vehículo a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorVehiculo()
    datos_vehiculo = {
        'placa': placa,
        'marca': marca,
        'modelo': modelo,
        'anio': anio,
        'cliente_id': cliente_id
    }
    
    resultado_validacion = validador.validar_vehiculo(datos_vehiculo)
    
    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")
    
    # Insertar el vehículo en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id)
        VALUES (?, ?, ?, ?, ?)
    """, (placa, marca, modelo, anio, cliente_id))
    conn.commit()
    conn.close()
    
    return cursor.lastrowid


def listar_vehiculos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehiculos")
    vehiculos = cursor.fetchall()
    conn.close()
    return vehiculos


def buscar_vehiculo_por_placa(placa):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehiculos WHERE placa = ?", (placa,))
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


def actualizar_vehiculo(placa, nueva_placa, marca, modelo, anio, cliente_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE vehiculos
        SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ?
        WHERE placa = ?
    """, (nueva_placa, marca, modelo, anio, cliente_id, placa))
    conn.commit()
    conn.close()


def actualizar_vehiculo_validado(placa, nueva_placa, marca, modelo, anio, cliente_id):
    """Actualiza un vehículo con validación"""
    # Validar los datos
    validador = ValidadorVehiculo()
    datos_vehiculo = {
        'placa': nueva_placa,
        'marca': marca,
        'modelo': modelo,
        'anio': anio,
        'cliente_id': cliente_id
    }

    resultado_validacion = validador.validar_vehiculo(datos_vehiculo)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Actualizar el vehículo en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE vehiculos
        SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ?
        WHERE placa = ?
    """, (nueva_placa, marca, modelo, anio, cliente_id, placa))
    conn.commit()
    conn.close()


def eliminar_vehiculo(placa):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM vehiculos WHERE placa = ?", (placa,))
    conn.commit()
    conn.close()