"""
Sistema de autenticación para el sistema de gestion de taller mecanico
archivo: auth_system.py
"""
from managers.usuarios_manager import usuarios_manager
from utils.access_control import set_current_user_role
import hashlib
import getpass


class AuthSystem:
    """
    Sistema de autenticación para el sistema de gestión de taller mecánico
    """

    def __init__(self):
        self.usuario_autenticado = None
        self.rol_autenticado = None
        self.autenticacion_activa = True  # Por defecto la autenticación está activa
        self._verificar_usuario_admin()

    def _verificar_usuario_admin(self):
        """
        Verifica si existe un usuario administrador, y si no, ofrece crear uno
        """
        # Verificar si hay al menos un usuario administrador
        admin_users = usuarios_manager.obtener_usuarios_por_rol('ADMINISTRADOR')
        if not admin_users:
            print("No se encontraron usuarios administradores.")
            print("Se recomienda crear un usuario administrador.")
            crear = input("¿Desea crear un usuario administrador ahora? (s/n): ")
            if crear.lower() == 's':
                self._crear_usuario_admin_inicial()

    def _crear_usuario_admin_inicial(self):
        """
        Crear un usuario administrador inicial
        """
        print("\n=== CREACIÓN DE USUARIO ADMINISTRADOR ===")
        try:
            nombre = input("Nombre completo para el administrador: ")
            email = input("Email para el administrador: ")
            password = getpass.getpass("Contraseña para el administrador: ")
            confirm_password = getpass.getpass("Confirmar contraseña: ")

            if password != confirm_password:
                print("Las contraseñas no coinciden.")
                return

            if len(password) < 6:
                print("La contraseña debe tener al menos 6 caracteres.")
                return

            password_hash = self.hash_password(password)

            # Crear usuario administrador
            user_id = usuarios_manager.crear_usuario(nombre, email, 'ADMINISTRADOR', password_hash)
            print(f"Usuario administrador creado exitosamente con ID: {user_id}")

        except Exception as e:
            print(f"Error al crear usuario administrador: {e}")

    def hash_password(self, password):
        """
        Hashear contraseña usando SHA-256
        """
        return hashlib.sha256(password.encode()).hexdigest()

    def login(self, email, password):
        """
        Intentar iniciar sesión con email y contraseña
        """
        try:
            password_hash = self.hash_password(password)
            usuario = usuarios_manager.autenticar_usuario(email, password_hash)

            if usuario:
                self.usuario_autenticado = usuario
                self.rol_autenticado = usuario['rol']
                return True, f"Bienvenido {usuario['nombre']} ({usuario['rol']})"
            else:
                return False, "Credenciales inválidas"
        except Exception as e:
            return False, f"Error de autenticación: {str(e)}"

    def prompt_login(self):
        """
        Solicitar credenciales al usuario
        """
        print("=== SISTEMA DE AUTENTICACIÓN ===")
        print("Por favor ingrese sus credenciales")

        email = input("Email: ")
        password = getpass.getpass("Contraseña: ")

        success, message = self.login(email, password)
        print(message)

        if success:
            print(f"\nAutenticación exitosa. Rol: {self.rol_autenticado}")
            return True
        else:
            print("\nAutenticación fallida.")
            return False

    def get_current_user_role(self):
        """
        Obtener el rol del usuario autenticado
        """
        return self.rol_autenticado if self.usuario_autenticado else 'INVITADO'

    def logout(self):
        """
        Cerrar sesión
        """
        self.usuario_autenticado = None
        self.rol_autenticado = None
        print("Sesión cerrada.")

    def set_autenticacion_activa(self, activa):
        """
        Activar o desactivar el sistema de autenticación
        """
        self.autenticacion_activa = activa
        estado = "activa" if activa else "inactiva"
        print(f"Autenticación {estado}")


# Instancia global del sistema de autenticación
auth_system = AuthSystem()