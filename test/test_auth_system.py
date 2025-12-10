"""
Script de prueba para verificar la funcionalidad de autenticación
archivo: test_auth_system.py
"""
from auth_system import auth_system
from managers.usuarios_manager import usuarios_manager
import hashlib


def test_auth_system():
    """
    Probar el sistema de autenticación
    """
    print("=== PRUEBA DEL SISTEMA DE AUTENTICACIÓN ===\n")
    
    # Crear un usuario de prueba
    print("Creando usuario de prueba...")
    password_hash = hashlib.sha256("testpass123".encode()).hexdigest()
    
    try:
        user_id = usuarios_manager.crear_usuario(
            "Test User",
            "test@example.com", 
            "USUARIO",
            password_hash
        )
        print(f"[OK] Usuario creado con ID: {user_id}")
    except Exception as e:
        print(f"[ERROR] No se pudo crear usuario de prueba: {e}")
        # Buscar un usuario existente para la prueba
        usuarios = usuarios_manager.listar_usuarios()
        if usuarios:
            user = usuarios[0]
            user_id = user['id']
            print(f"[INFO] Usando usuario existente ID: {user_id}, Email: {user['email']}")
    
    # Probar autenticación con credenciales correctas
    print("\nProbando autenticación con credenciales correctas...")
    success, message = auth_system.login("test@example.com", "testpass123")
    print(f"Resultado: {success} - {message}")
    
    # Probar autenticación con credenciales incorrectas
    print("\nProbando autenticación con credenciales incorrectas...")
    success, message = auth_system.login("test@example.com", "wrongpass")
    print(f"Resultado: {success} - {message}")
    
    # Verificar rol del usuario autenticado
    if success:
        rol = auth_system.get_current_user_role()
        print(f"\nRol del usuario autenticado: {rol}")
    
    # Cerrar sesión
    auth_system.logout()
    print(f"\nRol después de cerrar sesión: {auth_system.get_current_user_role()}")
    
    # Limpiar: eliminar usuario de prueba si fue creado
    try:
        usuarios_manager.eliminar_usuario(user_id)
        print(f"\n[OK] Usuario de prueba eliminado")
    except:
        print(f"\n[INFO] No se pudo eliminar usuario de prueba (posiblemente no creado durante esta prueba)")


def test_config_toggle():
    """
    Probar la funcionalidad de alternar la autenticación
    """
    print("\n=== PRUEBA DE ALTERNAR AUTENTICACIÓN ===")
    
    # Importar y verificar estado actual
    from auth_config import AUTENTICACION_ACTIVADA
    print(f"Estado actual de autenticación: {'ACTIVADA' if AUTENTICACION_ACTIVADA else 'DESACTIVADA'}")
    
    print("\nNOTA: Para alternar la autenticación, ejecute: python toggle_auth.py")


def main():
    """
    Función principal para ejecutar las pruebas
    """
    print("Sistema de Pruebas - Autenticación")
    print("==================================")
    
    test_auth_system()
    test_config_toggle()
    
    print("\nPruebas de autenticación completadas.")


if __name__ == "__main__":
    main()