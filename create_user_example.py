"""
Ejemplo de uso de la funcionalidad de usuarios con roles
archivo: create_user_example.py
"""
from repositories.base_repository import RepositoryFactory
from managers.usuarios_manager import usuarios_manager
from validaciones.validador_base import ValidadorBase
import hashlib
import getpass


def hash_password(password):
    """
    Función simple para hashear contraseñas usando SHA-256
    En producción, se recomienda usar bcrypt o una librería especializada
    """
    return hashlib.sha256(password.encode()).hexdigest()


def crear_usuario_interactivo():
    """
    Función para crear un usuario de forma interactiva con rol
    """
    print("=== CREAR NUEVO USUARIO ===")

    try:
        nombre = input("Nombre completo: ")

        # Validar nombre
        validador = ValidadorBase()
        if not validador.validar_nombre_bolivia(nombre):
            print("Error: Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")
            return

        email = input("Email: ")
        if not validador.validar_formato_email(email):
            print("Error: Email inválido. Formato incorrecto")
            return

        print("\nRoles disponibles:")
        print("1. ADMINISTRADOR - Acceso total al sistema")
        print("2. USUARIO - Acceso limitado a funciones básicas")
        print("3. INVITADO - Acceso solo de lectura")

        rol_opcion = input("Seleccione el rol (1-3): ")
        roles = {"1": "ADMINISTRADOR", "2": "USUARIO", "3": "INVITADO"}

        if rol_opcion not in roles:
            print("Error: Opción de rol inválida")
            return

        rol = roles[rol_opcion]

        print(f"\nPrivilegios del rol {rol}:")
        from utils.access_control import AccessControl
        permisos = AccessControl.get_permisos_usuario(rol)
        for modulo, acciones in permisos.items():
            if acciones:  # Solo mostrar módulos con permisos
                print(f"  {modulo}: {', '.join(acciones)}")
            else:
                print(f"  {modulo}: sin permisos")

        # Pedir contraseña de forma segura
        password = getpass.getpass("Contraseña: ")
        if len(password) < 6:  # Validación básica de longitud
            print("Error: La contraseña debe tener al menos 6 caracteres")
            return

        password_hash = hash_password(password)

        # Crear usuario
        user_id = usuarios_manager.crear_usuario(nombre, email, rol, password_hash)
        print(f"\n✓ Usuario creado exitosamente con ID: {user_id}")
        print(f"  - Nombre: {nombre}")
        print(f"  - Email: {email}")
        print(f"  - Rol: {rol}")

    except Exception as e:
        print(f"Error al crear usuario: {e}")


def listar_usuarios():
    """
    Listar todos los usuarios para verificar la creación
    """
    print("\n=== LISTA DE USUARIOS ===")
    usuarios = usuarios_manager.listar_usuarios()

    if not usuarios:
        print("No hay usuarios registrados.")
        return

    for usuario in usuarios:
        print(f"ID: {usuario['id']}, Nombre: {usuario['nombre']}, Email: {usuario['email']}, Rol: {usuario['rol']}")


def ver_permisos_rol():
    """
    Ver los privilegios de cada rol
    """
    print("\n=== PRIVILEGIOS POR ROL ===")
    from utils.access_control import AccessControl

    for rol in ["ADMINISTRADOR", "USUARIO", "INVITADO"]:
        print(f"\n{rol}:")
        permisos = AccessControl.get_permisos_usuario(rol)
        for modulo, acciones in permisos.items():
            if acciones:  # Solo mostrar módulos con permisos
                print(f"  {modulo}: {', '.join(acciones)}")
            else:
                print(f"  {modulo}: sin permisos")


def main():
    """
    Función principal para demostrar la funcionalidad de usuarios
    """
    print("Sistema de Gestión de Usuarios con Roles")
    print("========================================")

    while True:
        print("\nOpciones:")
        print("1. Crear nuevo usuario")
        print("2. Listar usuarios")
        print("3. Ver privilegios por rol")
        print("4. Salir")

        opcion = input("\nSeleccione una opción (1-4): ")

        if opcion == "1":
            crear_usuario_interactivo()
        elif opcion == "2":
            listar_usuarios()
        elif opcion == "3":
            ver_permisos_rol()
        elif opcion == "4":
            print("Saliendo...")
            break
        else:
            print("Opción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()