# managers/empleados_manager.py

from database.conexion import get_connection
from validaciones.validador_empleado import ValidadorEmpleado


def agregar_empleado(nombre, especialidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, especialidad)
        VALUES (?, ?)
    """, (nombre, especialidad))
    conn.commit()
    conn.close()


def agregar_empleado_con_telefono(nombre, especialidad, telefono):
    """Agrega un nuevo empleado y su número de teléfono a la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, especialidad)
        VALUES (?, ?)
    """, (nombre, especialidad))
    empleado_id = cursor.lastrowid

    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, empleado_id, tipo) VALUES (?, ?, 'empleado')",
            (telefono, empleado_id)
        )

    conn.commit()
    conn.close()

    return empleado_id


def agregar_empleado_validado(nombre, especialidad):
    """Agrega un nuevo empleado a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorEmpleado()
    datos_empleado = {
        'nombre': nombre,
        'especialidad': especialidad
    }

    resultado_validacion = validador.validar_empleado(datos_empleado)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Insertar el empleado en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, especialidad)
        VALUES (?, ?)
    """, (nombre, especialidad))
    conn.commit()
    conn.close()

    return cursor.lastrowid


def agregar_empleado_validado_con_telefono(nombre, especialidad, telefono):
    """Agrega un nuevo empleado con su número de teléfono a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorEmpleado()
    datos_empleado = {
        'nombre': nombre,
        'especialidad': especialidad
    }

    resultado_validacion = validador.validar_empleado(datos_empleado)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Validar teléfono si se proporciona
    if telefono and telefono.strip():
        resultado_validacion_telefono = validador.validar_telefono_empleado(telefono)
        if not resultado_validacion_telefono:
            raise ValueError(f"Error de validación: Teléfono inválido")

    # Insertar el empleado en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO empleados (nombre, especialidad)
        VALUES (?, ?)
    """, (nombre, especialidad))
    empleado_id = cursor.lastrowid

    # Insertar teléfono si se proporciona
    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, empleado_id, tipo) VALUES (?, ?, 'empleado')",
            (telefono, empleado_id)
        )

    conn.commit()
    conn.close()

    return empleado_id


def listar_empleados():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.id, e.nombre, e.especialidad, GROUP_CONCAT(t.telefono, ', ') as telefonos
        FROM empleados e
        LEFT JOIN telefonos t ON t.empleado_id = e.id AND t.tipo = 'empleado'
        GROUP BY e.id
    """)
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


def buscar_empleado_con_telefonos_por_id(empleado_id):
    """Busca un empleado por su ID incluyendo sus teléfonos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT e.*, GROUP_CONCAT(t.telefono, ', ') as telefonos
        FROM empleados e
        LEFT JOIN telefonos t ON t.empleado_id = e.id AND t.tipo = 'empleado'
        WHERE e.id = ?
        GROUP BY e.id
    """, (empleado_id,))
    empleado = cursor.fetchone()
    conn.close()
    return empleado


def actualizar_empleado(empleado_id, nombre, especialidad):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE empleados
        SET nombre = ?, especialidad = ?
        WHERE id = ?
    """, (nombre, especialidad, empleado_id))
    conn.commit()
    conn.close()


def actualizar_empleado_con_telefono(empleado_id, nombre, especialidad, nuevo_telefono):
    """Actualiza los datos de un empleado y su número de teléfono"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE empleados
        SET nombre = ?, especialidad = ?
        WHERE id = ?
    """, (nombre, especialidad, empleado_id))

    # Eliminar teléfonos anteriores del empleado
    cursor.execute("DELETE FROM telefonos WHERE empleado_id = ? AND tipo = 'empleado'", (empleado_id,))

    # Insertar nuevo teléfono si se proporciona
    if nuevo_telefono and nuevo_telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, empleado_id, tipo) VALUES (?, ?, 'empleado')",
            (nuevo_telefono, empleado_id)
        )

    conn.commit()
    conn.close()


def actualizar_empleado_validado(empleado_id, nombre, especialidad):
    """Actualiza un empleado con validación"""
    # Validar los datos
    validador = ValidadorEmpleado()
    datos_empleado = {
        'nombre': nombre,
        'especialidad': especialidad
    }

    resultado_validacion = validador.validar_empleado(datos_empleado)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Actualizar el empleado en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE empleados
        SET nombre = ?, especialidad = ?
        WHERE id = ?
    """, (nombre, especialidad, empleado_id))
    conn.commit()
    conn.close()


def actualizar_empleado_validado_con_telefono(empleado_id, nombre, especialidad, telefono):
    """Actualiza un empleado y su teléfono con validación"""
    # Validar los datos del empleado
    validador = ValidadorEmpleado()
    datos_empleado = {
        'nombre': nombre,
        'especialidad': especialidad
    }

    resultado_validacion_empleado = validador.validar_empleado(datos_empleado)

    if not resultado_validacion_empleado['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion_empleado['errores'])}")

    # Validar teléfono si se proporciona
    if telefono and telefono.strip():
        resultado_validacion_telefono = validador.validar_telefono_empleado(telefono)
        if not resultado_validacion_telefono:
            raise ValueError(f"Error de validación: Teléfono inválido")

    # Actualizar el empleado en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE empleados
        SET nombre = ?, especialidad = ?
        WHERE id = ?
    """, (nombre, especialidad, empleado_id))

    # Eliminar teléfonos anteriores del empleado
    cursor.execute("DELETE FROM telefonos WHERE empleado_id = ? AND tipo = 'empleado'", (empleado_id,))

    # Insertar nuevo teléfono si se proporciona
    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, empleado_id, tipo) VALUES (?, ?, 'empleado')",
            (telefono, empleado_id)
        )

    conn.commit()
    conn.close()


def eliminar_empleado(empleado_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Primero eliminar los teléfonos asociados al empleado
    cursor.execute("DELETE FROM telefonos WHERE empleado_id = ? AND tipo = 'empleado'", (empleado_id,))
    # Luego eliminar el empleado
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