# managers/empleados_manager.py

from database.conexion import get_connection
import re

def validar_datos_empleado(nombre, especialidad, telefono):
    """Valida los datos de entrada para un empleado"""
    errores = []

    if not nombre or len(nombre.strip()) == 0:
        errores.append("El nombre es obligatorio")
    elif len(nombre) > 100:
        errores.append("El nombre no puede exceder los 100 caracteres")

    if not especialidad or len(especialidad.strip()) == 0:
        errores.append("La especialidad es obligatoria")
    elif len(especialidad) > 100:
        errores.append("La especialidad no puede exceder los 100 caracteres")

    if telefono:
        # Validar que el teléfono contenga solo dígitos y caracteres permitidos
        telefono_limpio = re.sub(r'[^\d\s\-\+\(\)]', '', telefono)
        if telefono_limpio != telefono:
            errores.append("El teléfono contiene caracteres no válidos")
        elif len(telefono_limpio) > 20:
            errores.append("El teléfono no puede exceder los 20 caracteres")

    return errores

def agregar_empleado(nombre, especialidad, telefono):
    """Agrega un nuevo empleado a la base de datos con validación"""
    # Validar datos
    errores = validar_datos_empleado(nombre, especialidad, telefono)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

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
    """Actualiza un empleado con validación"""
    # Validar datos
    errores = validar_datos_empleado(nombre, especialidad, telefono)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))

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