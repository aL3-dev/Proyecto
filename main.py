from database.init_db import init_db
from database.migraciones import aplicar_migraciones
from cli.menu import menu_principal
from utils.logs import configurar_logs

def main():
    # Configurar logs
    configurar_logs()

    # Inicializar base de datos
    init_db()

    # Aplicar migraciones pendientes
    aplicar_migraciones()

    # Ejecutar menu principal
    menu_principal()

if __name__ == "__main__":
    main()