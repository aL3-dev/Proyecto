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
        print("Asegúrese de que todos los archivos de repositorios estén correctamente implementados.")

def main():
    # Inicializar base de datos
    init_db()

    # Verificar si se solicitó la demostración de repositorios
    if len(sys.argv) > 1 and sys.argv[1] == "--repo-demo":
        print("Ejecutando demostración de repositorios...")
        demo_repositorios()
    else:
        # Ejecutar menu principal
        menu_principal()

if __name__ == "__main__":
    main()