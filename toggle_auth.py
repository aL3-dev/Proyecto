"""
Herramienta para activar/desactivar la autenticación en el sistema
archivo: toggle_auth.py
"""

import os

def toggle_authentication():
    """
    Alternar entre activar y desactivar la autenticación
    """
    config_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth_config.py")

    # Leer el contenido actual del archivo de configuración
    with open(config_file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    # Verificar el estado actual de la autenticación
    if 'AUTENTICACION_ACTIVADA = True' in content:
        # Cambiar a desactivado
        new_content = content.replace('AUTENTICACION_ACTIVADA = True', 'AUTENTICACION_ACTIVADA = False')
        print("Autenticación DESACTIVADA")
        print("El sistema ahora iniciará sin requerir credenciales.")
    elif 'AUTENTICACION_ACTIVADA = False' in content:
        # Cambiar a activado
        new_content = content.replace('AUTENTICACION_ACTIVADA = False', 'AUTENTICACION_ACTIVADA = True')
        print("Autenticación ACTIVADA")
        print("El sistema ahora requerirá credenciales para iniciar.")
    else:
        print("Error: No se encontró la configuración de autenticación en auth_config.py")
        return

    # Escribir el nuevo contenido
    with open(config_file_path, 'w', encoding='utf-8') as file:
        file.write(new_content)

    print(f"Configuración actualizada en: {config_file_path}")


def get_auth_status():
    """
    Obtener el estado actual de la autenticación
    """
    config_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth_config.py")

    with open(config_file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    if 'AUTENTICACION_ACTIVADA = True' in content:
        return "ACTIVADA"
    elif 'AUTENTICACION_ACTIVADA = False' in content:
        return "DESACTIVADA"
    else:
        return "DESCONOCIDA"


def main():
    """
    Función principal para interactuar con la configuración de autenticación
    """
    print("=== SISTEMA DE GESTIÓN DE AUTENTICACIÓN ===")
    print(f"Estado actual: {get_auth_status()}")
    print()
    print("Opciones:")
    print("1. Activar autenticación")
    print("2. Desactivar autenticación")
    print("3. Ver estado actual")
    print("4. Salir")
    
    opcion = input("\nSeleccione una opción (1-4): ")
    
    if opcion == "1":
        # Asegurar que esté activada
        config_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth_config.py")
        with open(config_file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        if 'AUTENTICACION_ACTIVADA = False' in content:
            new_content = content.replace('AUTENTICACION_ACTIVADA = False', 'AUTENTICACION_ACTIVADA = True')
            with open(config_file_path, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print("Autenticación ACTIVADA")
        else:
            print("La autenticación ya está activada")
    elif opcion == "2":
        # Asegurar que esté desactivada
        config_file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth_config.py")
        with open(config_file_path, 'r', encoding='utf-8') as file:
            content = file.read()

        if 'AUTENTICACION_ACTIVADA = True' in content:
            new_content = content.replace('AUTENTICACION_ACTIVADA = True', 'AUTENTICACION_ACTIVADA = False')
            with open(config_file_path, 'w', encoding='utf-8') as file:
                file.write(new_content)
            print("Autenticación DESACTIVADA")
        else:
            print("La autenticación ya está desactivada")
    elif opcion == "3":
        print(f"Estado actual de autenticación: {get_auth_status()}")
    elif opcion == "4":
        print("Saliendo...")
        return
    else:
        print("Opción inválida")
        return
    
    print(f"Nuevo estado: {get_auth_status()}")


if __name__ == "__main__":
    main()