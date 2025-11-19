# managers/vehiculos_manager.py

from database.conexion import get_connection
import re

def validar_datos_vehiculo(placa, marca, modelo, anio, cliente_id):
    """Valida los datos de entrada para un vehículo"""
    errores = []

    if not placa or len(placa.strip()) == 0:
        errores.append("La placa es obligatoria")
    elif len(placa) > 10:
        errores.append("La placa no puede exceder los 10 caracteres")
    elif not re.match(r'^[A-Za-z0-9\s\-]+$', placa):
        errores.append("La placa contiene caracteres no válidos")

    if not marca or len(marca.strip()) == 0:
        errores.append("La marca es obligatoria")
    elif len(marca) > 50:
        errores.append("La marca no puede exceder los 50 caracteres")

    if not modelo or len(modelo.strip()) == 0:
        errores.append("El modelo es obligatorio")
    elif len(modelo) > 50:
        errores.append("El modelo no puede exceder los 50 caracteres")

    try:
        anio = int(anio)
        if anio < 1900 or anio > 2050:
            errores.append("El año debe estar entre 1900 y 2050")
    except ValueError:
        errores.append("El año debe ser un número válido")

    try:
        cliente_id = int(cliente_id)
        if cliente_id <= 0:
            errores.append("El ID del cliente debe ser un número positivo")
    except ValueError:
        errores.append("El ID del cliente debe ser un número válido")

    return errores

def agregar_vehiculo(placa, marca, modelo, anio, cliente_id):
    """Agrega un nuevo vehículo a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_vehiculo(placa, marca, modelo, anio, cliente_id)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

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
    """Actualiza un vehículo con validación"""
    # Validar datos
    errores = validar_datos_vehiculo(placa, marca, modelo, anio, cliente_id)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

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

