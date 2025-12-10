import sys
from database.init_db import init_db
from cli.menu import menu_principal

def demo_repositorios():
    """Función para demostrar el uso de la capa de repositorios"""
    try:
        from repositories.example_usage import example_usage
        example_usage()
    except ImportError as e:
        print(f"Error al importar ejemplo de repositorios: {e}")
        print("Asegurese de que todos los archivos de repositorios esten correctamente implementados.")

def main():
    # Inicializar base de datos
    init_db()

    # Verificar si la autenticación está activada
    from auth_config import AUTENTICACION_ACTIVADA

    if AUTENTICACION_ACTIVADA:
        print("Sistema de Gestión de Taller Mecánico - Autenticación Requerida")
        print("=" * 60)

        from auth_system import auth_system

        # Intentar autenticación
        login_exitoso = False
        max_intentos = 3
        intentos = 0

        while not login_exitoso and intentos < max_intentos:
            login_exitoso = auth_system.prompt_login()
            if not login_exitoso:
                intentos += 1
                if intentos < max_intentos:
                    print(f"Intento {intentos} fallido. {max_intentos - intentos} intentos restantes.")
                else:
                    print("Numero maximo de intentos alcanzado.")
                    return  # Salir del programa si falla la autenticación

        if login_exitoso:
            print("\nIniciando sesión en el sistema...")
            # Actualizar el rol en el menú principal
            from cli.menu import current_user_role
            import cli.menu
            cli.menu.current_user_role = auth_system.get_current_user_role()
            print(f"Rol del usuario actual: {cli.menu.current_user_role}")
    else:
        print("Sistema de Gestión de Taller Mecánico - Autenticación Desactivada")
        print("=" * 60)

        # Importar la configuración de restricciones para el modo invitado
        from auth_config import RESTRICCIONES_INVITADO_ACTIVADAS

        if RESTRICCIONES_INVITADO_ACTIVADAS:
            print("Accediendo como rol INVITADO con RESTRICCIONES (autenticación desactivada)")
        else:
            print("Accediendo como rol INVITADO SIN RESTRICCIONES (autenticación desactivada)")

        # Establecer el rol de usuario actual basado en las restricciones
        from cli.menu import current_user_role
        import cli.menu

        if RESTRICCIONES_INVITADO_ACTIVADAS:
            cli.menu.current_user_role = 'INVITADO_RESTRINGIDO'
        else:
            cli.menu.current_user_role = 'INVITADO'

        print(f"Rol del usuario actual: {cli.menu.current_user_role}")

    # Verificar si se solicitó la demostración de repositorios
    if len(sys.argv) > 1 and sys.argv[1] == "--repo-demo":
        print("Ejecutando demostración de repositorios...")
        demo_repositorios()
    else:
        # Ejecutar menu principal
        menu_principal()

if __name__ == "__main__":
    main()