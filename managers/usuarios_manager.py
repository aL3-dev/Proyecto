# managers/usuarios_manager.py

from database.conexion import get_connection
import hashlib
import secrets
from datetime import datetime

def hash_password(password):
    """Hashea una contraseña usando salt"""
    salt = secrets.token_hex(16)
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return salt + pwdhash.hex()

def verificar_contrasena(password, stored_password):
    """Verifica una contraseña contra su hash"""
    salt = stored_password[:32]
    stored_pwd = stored_password[32:]
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return pwdhash.hex() == stored_pwd

def validar_datos_usuario(username, password, nombre_completo, rol='usuario'):
    """Valida los datos de entrada para un usuario"""
    errores = []
    
    if not username or len(username.strip()) == 0:
        errores.append("El nombre de usuario es obligatorio")
    elif len(username) > 50:
        errores.append("El nombre de usuario no puede exceder los 50 caracteres")
    elif not username.replace('_', '').replace('.', '').replace('-', '').isalnum():
        errores.append("El nombre de usuario solo puede contener letras, números, guiones bajos, puntos y guiones")
    
    if not password or len(password) < 6:
        errores.append("La contraseña debe tener al menos 6 caracteres")
    
    if nombre_completo and len(nombre_completo) > 100:
        errores.append("El nombre completo no puede exceder los 100 caracteres")
    
    if rol not in ['administrador', 'usuario', 'supervisor']:
        errores.append("El rol debe ser 'administrador', 'usuario' o 'supervisor'")
    
    return errores

def crear_usuario(username, password, nombre_completo, rol='usuario'):
    """Crea un nuevo usuario con contraseña hasheada"""
    # Validar datos
    errores = validar_datos_usuario(username, password, nombre_completo, rol)
    if errores:
        raise ValueError("Errores de validación: " + "; ".join(errores))
    
    password_hash = hash_password(password)
    
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO usuarios (username, password_hash, rol, nombre_completo)
            VALUES (?, ?, ?, ?)
        """, (username, password_hash, rol, nombre_completo))
        conn.commit()
        return True
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def autenticar_usuario(username, password):
    """Autentica un usuario"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE username = ? AND activo = 1", (username,))
    usuario = cursor.fetchone()
    conn.close()
    
    if usuario and verificar_contrasena(password, usuario['password_hash']):
        return dict(usuario)
    return None

def listar_usuarios():
    """Devuelve todos los usuarios activos"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, rol, nombre_completo, fecha_creacion, activo FROM usuarios WHERE activo = 1")
    usuarios = cursor.fetchall()
    conn.close()
    return usuarios

def buscar_usuario_por_id(usuario_id):
    """Busca un usuario por su ID"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, rol, nombre_completo, fecha_creacion, activo FROM usuarios WHERE id = ?", (usuario_id,))
    usuario = cursor.fetchone()
    conn.close()
    return usuario

def actualizar_usuario(usuario_id, username=None, password=None, nombre_completo=None, rol=None, activo=None):
    """Actualiza los datos de un usuario"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Obtener datos actuales
    cursor.execute("SELECT * FROM usuarios WHERE id = ?", (usuario_id,))
    usuario_actual = cursor.fetchone()
    
    if not usuario_actual:
        conn.close()
        raise ValueError("Usuario no encontrado")
    
    # Si se proporciona una nueva contraseña, hashearla
    if password:
        new_password_hash = hash_password(password)
        cursor.execute("""
            UPDATE usuarios
            SET username = COALESCE(?, username),
                password_hash = ?,
                rol = COALESCE(?, rol),
                nombre_completo = COALESCE(?, nombre_completo),
                activo = COALESCE(?, activo)
            WHERE id = ?
        """, (username, new_password_hash, rol, nombre_completo, activo, usuario_id))
    else:
        cursor.execute("""
            UPDATE usuarios
            SET username = COALESCE(?, username),
                rol = COALESCE(?, rol),
                nombre_completo = COALESCE(?, nombre_completo),
                activo = COALESCE(?, activo)
            WHERE id = ?
        """, (username, rol, nombre_completo, activo, usuario_id))
    
    conn.commit()
    conn.close()

def eliminar_usuario(usuario_id):
    """Elimina un usuario (soft delete)"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET activo = 0 WHERE id = ?", (usuario_id,))
    conn.commit()
    conn.close()

def cambiar_estado_usuario(usuario_id, activo):
    """Cambia el estado activo/inactivo de un usuario"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET activo = ? WHERE id = ?", (int(activo), usuario_id))
    conn.commit()
    conn.close()

def verificar_permiso(usuario, permiso_requerido):
    """Verifica si un usuario tiene un permiso específico"""
    if not usuario:
        return False
    
    # Definir jerarquía de roles
    roles = {'usuario': 1, 'supervisor': 2, 'administrador': 3}
    
    rol_usuario = usuario.get('rol', 'usuario')
    
    if permiso_requerido == 'lectura':
        return True  # Todos los usuarios pueden leer
    elif permiso_requerido == 'escritura':
        return roles.get(rol_usuario, 1) >= 2  # supervisor o administrador
    elif permiso_requerido == 'admin':
        return rol_usuario == 'administrador'
    else:
        return False