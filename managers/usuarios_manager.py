"""
Manager para gestionar usuarios
archivo: managers/usuarios_manager.py
"""
from repositories.base_repository import RepositoryFactory
from validaciones.validador_base import ValidadorBase


class UsuariosManager:
    """
    Manager para operaciones de usuarios
    """
    def __init__(self):
        self.user_repo = RepositoryFactory.create_user_repository('sqlite')
        self.validador = ValidadorBase()

    def listar_usuarios(self):
        """Obtiene todos los usuarios"""
        return self.user_repo.get_all()

    def obtener_usuario_por_id(self, user_id):
        """Obtiene un usuario por su ID"""
        return self.user_repo.get_by_id(user_id)

    def obtener_usuario_por_email(self, email):
        """Obtiene un usuario por su email"""
        return self.user_repo.get_by_email(email)

    def obtener_usuarios_por_rol(self, rol):
        """Obtiene usuarios por rol"""
        return self.user_repo.get_by_role(rol)

    def crear_usuario(self, nombre, email, rol, password_hash):
        """Crea un nuevo usuario"""
        return self.user_repo.create(nombre, email, rol, password_hash)

    def actualizar_usuario(self, user_id, nombre, email, rol, password_hash):
        """Actualiza un usuario existente"""
        return self.user_repo.update(user_id, nombre, email, rol, password_hash)

    def eliminar_usuario(self, user_id):
        """Elimina un usuario"""
        return self.user_repo.delete(user_id)

    def autenticar_usuario(self, email, password_hash):
        """Autentica un usuario por email y contraseña"""
        return self.user_repo.authenticate(email, password_hash)

    def crear_usuario_validado(self, nombre, email, rol, password_hash):
        """Crea un nuevo usuario con validación de datos"""
        # Validar nombre
        if not self.validador.validar_nombre_bolivia(nombre):
            raise ValueError("Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")
        
        # Validar email
        if not self.validador.validar_formato_email(email):
            raise ValueError("Email inválido. Formato incorrecto")
        
        # Validar rol
        if rol not in ['ADMINISTRADOR', 'USUARIO', 'INVITADO']:
            raise ValueError("Rol inválido. Debe ser uno de: ADMINISTRADOR, USUARIO, INVITADO")
        
        # Validar password_hash (al menos no vacío)
        if not self.validador.validar_no_vacio(password_hash):
            raise ValueError("Password hash no puede estar vacío")
        
        # Crear usuario
        return self.user_repo.create(nombre, email, rol, password_hash)


# Instancia global del manager de usuarios
usuarios_manager = UsuariosManager()