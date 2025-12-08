"""
Script de prueba para verificar que todos los componentes del sistema DBA funcionen correctamente
archivo: test_dba_implementation.py
"""
import os
import sys
import sqlite3
from pathlib import Path

# Añadir el directorio raíz al path de Python
sys.path.insert(0, str(Path(__file__).parent))

def test_configuracion():
    """Prueba la configuracion del sistema"""
    print("1. Probando configuracion...")
    try:
        from config.settings import DB_PATH, APP_NAME
        print(f"   OK Configuracion cargada: {APP_NAME}")
        print(f"   OK Ruta de base de datos: {DB_PATH}")
        return True
    except Exception as e:
        print(f"   ERROR Error en configuracion: {e}")
        return False

def test_base_datos():
    """Prueba la conexion a la base de datos"""
    print("2. Probando base de datos...")
    try:
        from config.settings import DB_PATH
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Verificar si existen las tablas principales
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        # Las tablas que están en la base de datos actual
        current_tables = ['clientes', 'vehiculos', 'empleados', 'servicios', 'repuestos', 'cotizaciones']
        # Las tablas que están realmente presentes
        existing_tables = [t for t in current_tables if t in tables]

        print(f"   OK Tablas encontradas: {len(tables)} - {tables}")
        print(f"   OK Tablas esperadas en la BD actual: {current_tables}")
        print(f"   OK Tablas del sistema que estan presentes: {existing_tables}")

        # Verificar que las tablas principales existan
        missing_tables = [t for t in current_tables if t not in tables]
        if missing_tables:
            print(f"   ATENCION Tablas del sistema faltantes: {missing_tables}")
            print(f"   ATENCION Las tablas adicionales estan definidas en los esquemas DBA pero todavia no se han migrado")
        else:
            print(f"   OK Todas las tablas del sistema estan presentes")

        conn.close()
        return len(missing_tables) == 0
    except Exception as e:
        print(f"   ERROR Error en base de datos: {e}")
        return False

def test_repositorios():
    """Prueba la capa de repositorios"""
    print("3. Probando capa de repositorios...")
    try:
        from repositories.base_repository import RepositoryFactory

        # Probar creación de diferentes repositorios
        repos_to_test = [
            ('cliente', 'ClienteRepositorySQLite'),
            ('vehiculo', 'VehiculoRepositorySQLite'),
            ('empleado', 'EmpleadoRepositorySQLite'),
            ('user', 'UserRepositorySQLite'),
            ('logs', 'LogsRepositorySQLite'),
            ('audit', 'AuditRepositorySQLite')
        ]

        success_count = 0
        for repo_type, expected_class in repos_to_test:
            try:
                repo = getattr(RepositoryFactory, f'create_{repo_type}_repository')('sqlite')
                print(f"   OK {repo_type}_repository creado correctamente")
                success_count += 1
            except Exception as e:
                print(f"   ERROR {repo_type}_repository error: {e}")

        print(f"   OK {success_count}/{len(repos_to_test)} repositorios funcionan correctamente")
        return success_count == len(repos_to_test)
    except Exception as e:
        print(f"   ERROR Error en capa de repositorios: {e}")
        return False

def test_scripts():
    """Prueba que los scripts principales existan"""
    print("4. Probando existencia de scripts...")
    scripts_path = Path("scripts")
    required_scripts = [
        "backup_db.bat",
        "restore_db.bat",
        "run_migrations.bat",
        "migrator.py",
        "sqlite_maintenance.bat",
        "health_check.bat"
    ]

    success_count = 0
    for script in required_scripts:
        script_file = scripts_path / script
        if script_file.exists():
            print(f"   OK Script encontrado: {script}")
            success_count += 1
        else:
            print(f"   ERROR Script faltante: {script}")

    print(f"   OK {success_count}/{len(required_scripts)} scripts estan presentes")
    return success_count == len(required_scripts)

def test_documentacion():
    """Prueba que la documentacion este presente"""
    print("5. Probando documentacion...")
    docs_path = Path("docs") / "runbooks"
    required_docs = [
        "backup_runbook.md",
        "restore_runbook.md",
        "maintenance_runbook.md",
        "migration_runbook.md",
        "dba_operations_runbook.md"
    ]

    success_count = 0
    for doc in required_docs:
        doc_file = docs_path / doc
        if doc_file.exists():
            print(f"   OK Documento encontrado: {doc}")
            success_count += 1
        else:
            print(f"   ERROR Documento faltante: {doc}")

    # También verificar otros docs importantes
    db_docs_path = Path("docs") / "database"
    db_docs = [
        "ER_diagram.png",
        "model_description.md",
        "dictionary_of_data.md",
        "normalization_report.md"
    ]

    for doc in db_docs:
        doc_file = db_docs_path / doc
        if doc_file.exists():
            print(f"   OK Documento encontrado: {doc}")
            success_count += 1
        else:
            print(f"   ERROR Documento faltante: {doc}")

    total_docs = len(required_docs) + len(db_docs)
    print(f"   OK {success_count}/{total_docs} documentos estan presentes")
    return success_count == total_docs

def main():
    print("Iniciando prueba de implementacion DBA completa...")
    print("=" * 50)

    results = []
    results.append(test_configuracion())
    results.append(test_base_datos())
    results.append(test_repositorios())
    results.append(test_scripts())
    results.append(test_documentacion())

    print("=" * 50)
    print(f"Resultados: {sum(results)}/{len(results)} componentes funcionando correctamente")

    if all(results):
        print("OK! Toda la implementacion DBA esta funcionando correctamente!")
        return True
    else:
        print("ATENCION: Algunos componentes necesitan revision")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)