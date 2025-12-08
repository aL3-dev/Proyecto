# managers/clientes_manager.py

from database.conexion import get_connection
from validaciones.validador_cliente import ValidadorCliente


def agregar_cliente(nombre, direccion):
    """Agrega un nuevo cliente a la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, direccion) VALUES (?, ?)",
        (nombre, direccion)
    )
    conn.commit()
    conn.close()


def agregar_cliente_con_telefono(nombre, direccion, telefono):
    """Agrega un nuevo cliente y su número de teléfono a la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, direccion) VALUES (?, ?)",
        (nombre, direccion)
    )
    cliente_id = cursor.lastrowid

    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, cliente_id, tipo) VALUES (?, ?, 'cliente')",
            (telefono, cliente_id)
        )

    conn.commit()
    conn.close()

    return cliente_id


def agregar_cliente_validado(nombre, direccion):
    """Agrega un nuevo cliente a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorCliente()
    datos_cliente = {
        'nombre': nombre,
        'direccion': direccion
    }

    resultado_validacion = validador.validar_cliente(datos_cliente)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Insertar el cliente en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, direccion) VALUES (?, ?)",
        (nombre, direccion)
    )
    conn.commit()
    conn.close()

    return cursor.lastrowid


def agregar_cliente_validado_con_telefono(nombre, direccion, telefono):
    """Agrega un nuevo cliente con su número de teléfono a la base de datos con validación"""
    # Validar los datos
    validador = ValidadorCliente()
    datos_cliente = {
        'nombre': nombre,
        'direccion': direccion
    }

    resultado_validacion = validador.validar_cliente(datos_cliente)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Validar teléfono si se proporciona
    if telefono and telefono.strip():
        resultado_validacion_telefono = validador.validar_telefono_cliente(telefono)
        if not resultado_validacion_telefono:
            raise ValueError(f"Error de validación: Teléfono inválido")

    # Insertar el cliente en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO clientes (nombre, direccion) VALUES (?, ?)",
        (nombre, direccion)
    )
    cliente_id = cursor.lastrowid

    # Insertar teléfono si se proporciona
    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, cliente_id, tipo) VALUES (?, ?, 'cliente')",
            (telefono, cliente_id)
        )

    conn.commit()
    conn.close()

    return cliente_id


def listar_clientes():
    """Devuelve todos los clientes"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.id, c.nombre, c.direccion, GROUP_CONCAT(t.telefono, ', ') as telefonos
        FROM clientes c
        LEFT JOIN telefonos t ON t.cliente_id = c.id AND t.tipo = 'cliente'
        GROUP BY c.id
    """)
    clientes = cursor.fetchall()
    conn.close()
    return clientes


def buscar_cliente_por_id(cliente_id):
    """Busca un cliente por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE id = ?", (cliente_id,))
    cliente = cursor.fetchone()
    conn.close()
    return cliente


def buscar_cliente_con_telefonos_por_id(cliente_id):
    """Busca un cliente por su ID incluyendo sus teléfonos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.*, GROUP_CONCAT(t.telefono, ', ') as telefonos
        FROM clientes c
        LEFT JOIN telefonos t ON t.cliente_id = c.id AND t.tipo = 'cliente'
        WHERE c.id = ?
        GROUP BY c.id
    """, (cliente_id,))
    cliente = cursor.fetchone()
    conn.close()
    return cliente


def buscar_cliente_por_nombre(nombre):
    """Busca clientes por su nombre"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes WHERE nombre LIKE ?", ('%' + nombre + '%',))
    clientes = cursor.fetchall()
    conn.close()
    return clientes


def actualizar_cliente(cliente_id, nombre, direccion):
    """Actualiza los datos de un cliente"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nombre = ?, direccion = ?
        WHERE id = ?
    """, (nombre, direccion, cliente_id))
    conn.commit()
    conn.close()


def actualizar_cliente_con_telefono(cliente_id, nombre, direccion, nuevo_telefono):
    """Actualiza los datos de un cliente y su número de teléfono"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nombre = ?, direccion = ?
        WHERE id = ?
    """, (nombre, direccion, cliente_id))

    # Eliminar teléfonos anteriores del cliente
    cursor.execute("DELETE FROM telefonos WHERE cliente_id = ? AND tipo = 'cliente'", (cliente_id,))

    # Insertar nuevo teléfono si se proporciona
    if nuevo_telefono and nuevo_telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, cliente_id, tipo) VALUES (?, ?, 'cliente')",
            (nuevo_telefono, cliente_id)
        )

    conn.commit()
    conn.close()


def actualizar_cliente_validado(cliente_id, nombre, direccion):
    """Actualiza los datos de un cliente con validación"""
    # Validar los datos
    validador = ValidadorCliente()
    datos_cliente = {
        'nombre': nombre,
        'direccion': direccion
    }

    resultado_validacion = validador.validar_cliente(datos_cliente)

    if not resultado_validacion['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion['errores'])}")

    # Actualizar el cliente en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nombre = ?, direccion = ?
        WHERE id = ?
    """, (nombre, direccion, cliente_id))
    conn.commit()
    conn.close()


def actualizar_cliente_validado_con_telefono(cliente_id, nombre, direccion, telefono):
    """Actualiza los datos de un cliente y su teléfono con validación"""
    # Validar los datos del cliente
    validador = ValidadorCliente()
    datos_cliente = {
        'nombre': nombre,
        'direccion': direccion
    }

    resultado_validacion_cliente = validador.validar_cliente(datos_cliente)

    if not resultado_validacion_cliente['es_valido']:
        raise ValueError(f"Error de validación: {', '.join(resultado_validacion_cliente['errores'])}")

    # Validar teléfono si se proporciona
    if telefono and telefono.strip():
        resultado_validacion_telefono = validador.validar_telefono_cliente(telefono)
        if not resultado_validacion_telefono:
            raise ValueError(f"Error de validación: Teléfono inválido")

    # Actualizar el cliente en la base de datos
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE clientes
        SET nombre = ?, direccion = ?
        WHERE id = ?
    """, (nombre, direccion, cliente_id))

    # Eliminar teléfonos anteriores del cliente
    cursor.execute("DELETE FROM telefonos WHERE cliente_id = ? AND tipo = 'cliente'", (cliente_id,))

    # Insertar nuevo teléfono si se proporciona
    if telefono and telefono.strip():
        cursor.execute(
            "INSERT INTO telefonos (telefono, cliente_id, tipo) VALUES (?, ?, 'cliente')",
            (telefono, cliente_id)
        )

    conn.commit()
    conn.close()


def eliminar_cliente(cliente_id):
    """Elimina un cliente por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    # Primero eliminar los teléfonos asociados al cliente
    cursor.execute("DELETE FROM telefonos WHERE cliente_id = ? AND tipo = 'cliente'", (cliente_id,))
    # Luego eliminar el cliente
    cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conn.commit()
    conn.close()