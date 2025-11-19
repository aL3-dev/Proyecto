# inicializar_sistema.py
from managers.usuarios_manager import crear_usuario
from database.migraciones import aplicar_migraciones
from database.init_db import init_db
from utils.logs import configurar_logs

def inicializar_sistema():
    """Función para inicializar el sistema con datos básicos"""
    # Configurar logs
    configurar_logs()
    
    # Inicializar base de datos
    init_db()
    
    # Aplicar migraciones
    aplicar_migraciones()
    
    print("Inicializando sistema...")
    
    # Crear usuario administrador por defecto si no existe
    try:
        # Verificar si ya existe un usuario administrador
        from database.conexion import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM usuarios WHERE rol = 'administrador'")
        count = cursor.fetchone()[0]
        conn.close()
        
        if count == 0:
            # Crear usuario administrador por defecto
            crear_usuario(
                username="admin",
                password="admin123",
                nombre_completo="Administrador del Sistema",
                rol="administrador"
            )
            print("Usuario administrador creado:")
            print("  Usuario: admin")
            print("  Contraseña: admin123")
            print("  Rol: administrador")
        else:
            print("Ya existe al menos un usuario administrador en el sistema.")
            
    except Exception as e:
        print(f"Error al inicializar el sistema: {e}")
    
    print("Sistema inicializado correctamente.")

if __name__ == "__main__":
    inicializar_sistema()