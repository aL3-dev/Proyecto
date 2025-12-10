"""
Control de acceso basado en roles para el sistema de gestion de taller mecanico
archivo: utils/access_control.py
"""
from functools import wraps
from managers.usuarios_manager import usuarios_manager


class AccessControl:
    """
    Clase para control de acceso basado en roles
    """
    
    # Definición de privilegios por rol
    PERMISSIONS = {
        'ADMINISTRADOR': {
            'clientes': ['create', 'read', 'update', 'delete'],
            'vehiculos': ['create', 'read', 'update', 'delete'],
            'empleados': ['create', 'read', 'update', 'delete'],
            'servicios': ['create', 'read', 'update', 'delete'],
            'repuestos': ['create', 'read', 'update', 'delete'],
            'cotizaciones': ['create', 'read', 'update', 'delete'],
            'usuarios': ['create', 'read', 'update', 'delete'],  # Puede gestionar usuarios
            'administracion': ['access']  # Acceso a funciones administrativas
        },
        'USUARIO': {
            'clientes': ['read', 'update'],
            'vehiculos': ['read', 'update'],
            'empleados': ['read'],
            'servicios': ['create', 'read', 'update'],
            'repuestos': ['read', 'update'],
            'cotizaciones': ['create', 'read'],
            'usuarios': ['read'],
            'administracion': []  # No puede acceder a funciones administrativas
        },
        'INVITADO': {
            'clientes': ['read'],  # Solo lectura
            'vehiculos': ['read'],
            'empleados': ['read'],
            'servicios': ['read'],
            'repuestos': ['read'],
            'cotizaciones': ['read'],
            'usuarios': ['read'],
            'administracion': []  # No puede acceder a funciones administrativas
        },
        'INVITADO_RESTRINGIDO': {
            'clientes': ['read'],  # Solo lectura
            'vehiculos': ['read'],
            'empleados': ['read'],
            'servicios': ['read'],
            'repuestos': ['read'],
            'cotizaciones': ['read'],
            'usuarios': ['read'],
            'administracion': []  # No puede acceder a funciones administrativas
        }
    }

    @staticmethod
    def tiene_permiso(usuario_rol, modulo, accion):
        """
        Verifica si un usuario con un rol específico tiene permiso para realizar una acción en un módulo
        """
        if usuario_rol in AccessControl.PERMISSIONS:
            if modulo in AccessControl.PERMISSIONS[usuario_rol]:
                return accion in AccessControl.PERMISSIONS[usuario_rol][modulo]
        return False

    @staticmethod
    def verificar_acceso(usuario_rol, modulo, accion):
        """
        Verifica si un usuario puede acceder a una función específica
        """
        return AccessControl.tiene_permiso(usuario_rol, modulo, accion)

    @staticmethod
    def get_permisos_usuario(usuario_rol):
        """
        Obtiene todos los permisos de un rol específico
        """
        if usuario_rol in AccessControl.PERMISSIONS:
            return AccessControl.PERMISSIONS[usuario_rol]
        return {}


def require_permission(modulo, accion):
    """
    Decorador para verificar permisos antes de ejecutar una función
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Suponemos que el rol del usuario está disponible en el contexto
            # En una implementación real, esto se obtendría de la sesión del usuario
            if hasattr(wrapper, 'current_user_role'):
                rol = wrapper.current_user_role
            else:
                # Por defecto, si no hay rol definido, se asume INVITADO
                rol = 'INVITADO'
            
            if AccessControl.verificar_acceso(rol, modulo, accion):
                return func(*args, **kwargs)
            else:
                raise PermissionError(f"El rol '{rol}' no tiene permiso para '{accion}' en '{modulo}'")
        return wrapper
    return decorator


def set_current_user_role(usuario_id):
    """
    Función para establecer el rol del usuario actual en el sistema
    """
    usuario = usuarios_manager.obtener_usuario_por_id(usuario_id)
    if usuario:
        rol = usuario['rol']
        # Esta función se integraría con el sistema de sesión real
        return rol
    return None