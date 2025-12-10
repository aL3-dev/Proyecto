"""
Script de prueba para verificar el control de acceso por roles
archivo: test_access_control.py
"""
from utils.access_control import AccessControl
from managers.usuarios_manager import usuarios_manager
from cli.menu import set_user_role, current_user_role
import hashlib


def test_permissions():
    """
    Probar los permisos para cada rol
    """
    print("=== PRUEBA DE PERMISOS POR ROL ===\n")
    
    roles = ["ADMINISTRADOR", "USUARIO", "INVITADO"]
    
    for rol in roles:
        print(f"Rol: {rol}")
        permisos = AccessControl.get_permisos_usuario(rol)
        for modulo, acciones in permisos.items():
            if acciones:  # Solo mostrar módulos con permisos
                print(f"  {modulo}: {', '.join(acciones)}")
            else:
                print(f"  {modulo}: sin permisos")
        print()


def test_access_verification():
    """
    Probar la verificación de acceso
    """
    print("=== PRUEBA DE VERIFICACIÓN DE ACCESO ===\n")
    
    # Pruebas de acceso para diferentes combinaciones rol/módulo/acción
    test_cases = [
        ("ADMINISTRADOR", "clientes", "create"),
        ("ADMINISTRADOR", "usuarios", "delete"),
        ("USUARIO", "clientes", "read"),
        ("USUARIO", "usuarios", "create"),  # No debe tener acceso
        ("INVITADO", "clientes", "read"),
        ("INVITADO", "clientes", "create"),  # No debe tener acceso
        ("ADMINISTRADOR", "administracion", "access"),
        ("USUARIO", "administracion", "access"),  # No debe tener acceso
        ("INVITADO", "administracion", "access"),  # No debe tener acceso
    ]
    
    for rol, modulo, accion in test_cases:
        tiene_acceso = AccessControl.verificar_acceso(rol, modulo, accion)
        estado = "+" if tiene_acceso else "-"
        print(f"{estado} {rol} -> {modulo}:{accion} = {tiene_acceso}")

    print()


def test_user_creation():
    """
    Probar la creación de usuarios con diferentes roles
    """
    print("=== PRUEBA DE CREACIÓN DE USUARIOS ===\n")
    
    # Crear usuarios de prueba
    users_to_create = [
        ("Admin Test", "admin@test.com", "ADMINISTRADOR", "adminpass123"),
        ("User Test", "user@test.com", "USUARIO", "userpass123"),
        ("Guest Test", "guest@test.com", "INVITADO", "guestpass123"),
    ]
    
    created_users = []
    
    for nombre, email, rol, password in users_to_create:
        try:
            # Hashear la contraseña
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            
            # Intentar crear el usuario
            user_id = usuarios_manager.crear_usuario(nombre, email, rol, password_hash)
            print(f"[OK] Usuario '{nombre}' con rol '{rol}' creado con ID: {user_id}")
            created_users.append(user_id)
        except Exception as e:
            print(f"[ERROR] Error al crear usuario '{nombre}': {e}")

    print()

    # Listar usuarios creados
    print("=== LISTA DE USUARIOS CREADOS ===")
    all_users = usuarios_manager.listar_usuarios()
    for user in all_users:
        print(f"ID: {user['id']}, Nombre: {user['nombre']}, Email: {user['email']}, Rol: {user['rol']}")

    print()

    # Limpiar usuarios de prueba (eliminar los que creamos)
    for user_id in created_users:
        try:
            usuarios_manager.eliminar_usuario(user_id)
            print(f"[OK] Usuario con ID {user_id} eliminado")
        except Exception as e:
            print(f"[ERROR] Error al eliminar usuario con ID {user_id}: {e}")


def test_menu_integration():
    """
    Probar la integración con el menú
    """
    print("=== PRUEBA DE INTEGRACIÓN CON EL MENÚ ===\n")
    
    # Simular diferentes roles y verificar acceso a diferentes módulos
    roles = ["ADMINISTRADOR", "USUARIO", "INVITADO"]
    modulos = ["clientes", "vehiculos", "usuarios", "administracion"]
    
    for rol in roles:
        print(f"Rol: {rol}")
        for modulo in modulos:
            # Verificar si puede leer (permiso básico)
            puede_leer = AccessControl.verificar_acceso(rol, modulo, 'read')
            # Verificar si puede crear (permiso más restrictivo)
            puede_crear = AccessControl.verificar_acceso(rol, modulo, 'create')
            # Verificar si puede acceder a administración
            puede_admin = AccessControl.verificar_acceso(rol, 'administracion', 'access')
            
            print(f"  {modulo}: leer={puede_leer}, crear={puede_crear}, admin={puede_admin}")
        print()


def main():
    """
    Función principal para ejecutar todas las pruebas
    """
    print("Sistema de Pruebas - Control de Acceso por Roles")
    print("================================================\n")
    
    test_permissions()
    test_access_verification()
    test_user_creation()
    test_menu_integration()
    
    print("Todas las pruebas completadas.")


if __name__ == "__main__":
    main()