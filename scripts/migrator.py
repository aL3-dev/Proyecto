"""
Script para ejecutar migraciones de base de datos
migrator.py
"""
import os
import sqlite3
import re
from pathlib import Path

def get_current_version(db_path):
    """Obtiene la version actual de la base de datos"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT version FROM schema_version ORDER BY version DESC LIMIT 1")
        result = cursor.fetchone()
        if result:
            return result[0]
        else:
            # Si no existe la tabla, inicializar en 0
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS schema_version (
                    version INTEGER PRIMARY KEY,
                    applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            cursor.execute("INSERT INTO schema_version (version) VALUES (0)")
            conn.commit()
            return 0
    except sqlite3.OperationalError:
        # Si no existe la tabla schema_version, crearla
        cursor.execute("""
            CREATE TABLE schema_version (
                version INTEGER PRIMARY KEY,
                applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        cursor.execute("INSERT INTO schema_version (version) VALUES (0)")
        conn.commit()
        return 0
    finally:
        conn.close()

def apply_migration(db_path, migration_path, version):
    """Aplica una migracion a la base de datos"""
    print(f"Ejecutando migracion V{version}: {migration_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        with open(migration_path, 'r', encoding='utf-8') as f:
            sql_script = f.read()
        
        # Dividir el script en sentencias individuales
        statements = sql_script.split(';')
        for statement in statements:
            statement = statement.strip()
            if statement:
                cursor.execute(statement)
        
        # Registrar que esta migracion se ha aplicado
        cursor.execute("INSERT INTO schema_version (version) VALUES (?)", (version,))
        conn.commit()
        print(f"Migracion V{version} aplicada exitosamente.")
        
    except Exception as e:
        print(f"Error al aplicar migracion V{version}: {str(e)}")
        conn.rollback()
        raise
    finally:
        conn.close()

def run_migrations(db_path, migrations_dir):
    """Ejecuta todas las migraciones pendientes"""
    current_version = get_current_version(db_path)
    print(f"Version actual de la base de datos: V{current_version}")
    
    # Obtener todas las migraciones disponibles
    migration_files = []
    for file_path in Path(migrations_dir).glob("*.sql"):
        match = re.match(r'V(\d+)__', file_path.name)
        if match:
            version = int(match.group(1))
            migration_files.append((version, str(file_path)))
    
    migration_files.sort(key=lambda x: x[0])
    
    applied_count = 0
    for version, path in migration_files:
        if version > current_version:
            apply_migration(db_path, path, version)
            applied_count += 1
    
    if applied_count == 0:
        print("No hay migraciones pendientes por aplicar.")
    else:
        print(f"Se aplicaron {applied_count} migraciones.")

if __name__ == "__main__":
    # Directorio del script
    script_dir = Path(__file__).parent
    db_path = script_dir.parent / "database" / "taller.db"
    migrations_dir = script_dir.parent / "ImplementacionDBA" / "migrations" / "sqlite"
    
    # Asegurarse que la base de datos existe
    if not db_path.exists():
        print(f"La base de datos no existe en: {db_path}")
        print("Inicializando base de datos...")
        from database.init_db import init_db
        init_db()
    
    run_migrations(str(db_path), str(migrations_dir))