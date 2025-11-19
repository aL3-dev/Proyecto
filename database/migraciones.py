# database/migraciones.py
import sqlite3
from .conexion import get_connection
from config.settings import DB_PATH
from utils.logs import registrar_operacion, registrar_error

def aplicar_migraciones():
    """Aplica migraciones pendientes a la base de datos"""
    try:
        conn = get_connection()
        cursor = conn.cursor()
        
        # Crear tabla para rastrear migraciones si no existe
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS migraciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE,
                descripcion TEXT,
                fecha_aplicacion TEXT DEFAULT CURRENT_TIMESTAMP,
                aplicada INTEGER DEFAULT 0
            )
        """)
        
        # Verificar migraciones aplicadas
        cursor.execute("SELECT nombre FROM migraciones WHERE aplicada = 1")
        migraciones_aplicadas = [m[0] for m in cursor.fetchall()]
        
        # Definir migraciones
        migraciones = [
            (
                "add_estado_cliente", 
                "Agregar columna estado a la tabla clientes",
                """
                ALTER TABLE clientes 
                ADD COLUMN estado TEXT DEFAULT 'activo'
                """
            ),
            (
                "add_fecha_registro_vehiculo", 
                "Agregar columna fecha_registro a la tabla vehiculos",
                """
                ALTER TABLE vehiculos 
                ADD COLUMN fecha_registro TEXT DEFAULT CURRENT_TIMESTAMP
                """
            ),
            (
                "add_estado_empleado", 
                "Agregar columna estado a la tabla empleados",
                """
                ALTER TABLE empleados 
                ADD COLUMN estado TEXT DEFAULT 'activo'
                """
            ),
        ]
        
        migraciones_aplicadas_count = 0
        
        # Aplicar migraciones pendientes
        for nombre, descripcion, sql in migraciones:
            if nombre not in migraciones_aplicadas:
                try:
                    cursor.execute(sql)
                    cursor.execute(
                        "INSERT INTO migraciones (nombre, descripcion, aplicada) VALUES (?, ?, 1)", 
                        (nombre, descripcion)
                    )
                    print(f"Migración aplicada: {nombre} - {descripcion}")
                    migraciones_aplicadas_count += 1
                    registrar_operacion("Sistema", "Migración de BD", f"Migración {nombre} aplicada exitosamente")
                except sqlite3.OperationalError as e:
                    # Si la migración ya fue aplicada (por ejemplo, columna ya existe), registrarla como aplicada
                    if "duplicate column name" in str(e).lower() or "already exists" in str(e).lower():
                        cursor.execute(
                            "INSERT OR IGNORE INTO migraciones (nombre, descripcion, aplicada) VALUES (?, ?, 1)", 
                            (nombre, descripcion)
                        )
                        print(f"Migración ya aplicada previamente: {nombre}")
                    else:
                        print(f"Error aplicando migración {nombre}: {e}")
                        registrar_error(e, f"Migración {nombre}", "Sistema")
        
        conn.commit()
        conn.close()
        
        if migraciones_aplicadas_count > 0:
            print(f"Se aplicaron {migraciones_aplicadas_count} migraciones nuevas.")
        else:
            print("No se encontraron migraciones pendientes.")
            
    except Exception as e:
        registrar_error(e, "Aplicar Migraciones", "Sistema")
        raise e

def listar_migraciones():
    """Lista todas las migraciones y su estado"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM migraciones ORDER BY fecha_aplicacion")
    migraciones = cursor.fetchall()
    
    conn.close()
    return migraciones

def crear_nueva_migracion(nombre, descripcion, sql):
    """Crea una nueva migración en la base de datos"""
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Asegurarse de que la tabla migraciones existe
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS migraciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT UNIQUE,
                descripcion TEXT,
                fecha_aplicacion TEXT DEFAULT CURRENT_TIMESTAMP,
                aplicada INTEGER DEFAULT 0
            )
        """)

        cursor.execute(
            "INSERT INTO migraciones (nombre, descripcion, aplicada) VALUES (?, ?, 0)",
            (nombre, descripcion)
        )
        conn.commit()
        print(f"Nueva migración registrada: {nombre}")

        # Aplicar la migración inmediatamente
        cursor.execute(sql)
        cursor.execute("UPDATE migraciones SET aplicada = 1 WHERE nombre = ?", (nombre,))
        conn.commit()
        print(f"Migración aplicada: {nombre}")

        registrar_operacion("Sistema", "Nueva Migración", f"Migración {nombre} creada y aplicada")

    except Exception as e:
        conn.rollback()
        registrar_error(e, f"Nueva Migración {nombre}", "Sistema")
        raise e
    finally:
        conn.close()