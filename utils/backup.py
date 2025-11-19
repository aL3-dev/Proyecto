# utils/backup.py
import sqlite3
import shutil
import os
from datetime import datetime
from config.settings import DB_PATH
from .logs import registrar_operacion

def crear_backup():
    """Crea un backup de la base de datos"""
    try:
        backup_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'backups')
        os.makedirs(backup_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_filename = f"taller_backup_{timestamp}.db"
        backup_path = os.path.join(backup_dir, backup_filename)
        
        # Copiar el archivo de base de datos
        shutil.copy2(DB_PATH, backup_path)
        
        # Registrar la operación
        registrar_operacion("Sistema", "Backup de BD", f"Backup creado: {backup_path}")
        
        print(f"Backup creado exitosamente: {backup_path}")
        return backup_path
    except Exception as e:
        # Registrar el error
        from .logs import registrar_error
        registrar_error(e, "Crear Backup", "Sistema")
        raise e

def restaurar_backup(backup_path):
    """Restaura la base de datos desde un backup"""
    try:
        if not os.path.exists(backup_path):
            raise FileNotFoundError(f"El archivo de backup no existe: {backup_path}")
        
        # Hacer copia de seguridad de la base actual antes de restaurar
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_actual = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 
            'backups', 
            f"taller_backup_anterior_{timestamp}.db"
        )
        shutil.copy2(DB_PATH, backup_actual)
        
        shutil.copy2(backup_path, DB_PATH)
        
        # Registrar la operación
        registrar_operacion("Sistema", "Restaurar Backup", f"BD restaurada desde: {backup_path}. Copia de seguridad anterior: {backup_actual}")
        
        print(f"Base de datos restaurada desde: {backup_path}")
    except Exception as e:
        # Registrar el error
        from .logs import registrar_error
        registrar_error(e, "Restaurar Backup", "Sistema")
        raise e

def listar_backups():
    """Lista todos los archivos de backup disponibles"""
    backup_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'backups')
    
    if not os.path.exists(backup_dir):
        return []
    
    backups = []
    for archivo in os.listdir(backup_dir):
        if archivo.endswith('.db') and archivo.startswith('taller_backup_'):
            ruta_completa = os.path.join(backup_dir, archivo)
            tamano = os.path.getsize(ruta_completa)
            fecha_modificacion = datetime.fromtimestamp(os.path.getmtime(ruta_completa))
            backups.append({
                'nombre': archivo,
                'ruta': ruta_completa,
                'tamano': tamano,
                'fecha': fecha_modificacion
            })
    
    # Ordenar por fecha (más reciente primero)
    backups.sort(key=lambda x: x['fecha'], reverse=True)
    return backups