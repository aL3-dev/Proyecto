# database/init_db.py
from .conexion import get_connection

def migrate_data():
    """Migrate data from old database structure to new structure"""
    conn = get_connection()
    cursor = conn.cursor()

    # Check if old structure tables exist
    tables_query = "SELECT name FROM sqlite_master WHERE type='table'"
    cursor.execute(tables_query)
    existing_tables = [table[0] for table in cursor.fetchall()]

    # Only run migration if this is the first time and we have old structure
    migration_check_query = "SELECT name FROM sqlite_master WHERE type='table' AND name='migration_completed'"
    cursor.execute(migration_check_query)
    migration_completed = cursor.fetchone()

    if migration_completed:
        # Migration already completed, nothing to do
        conn.close()
        return

    # Handle vehiculos table migration (from auto-increment id to placa as primary key)
    if 'vehiculos' in existing_tables:
        # Check if vehiculos table has the old structure with both id and placa columns
        cursor.execute("PRAGMA table_info(vehiculos)")
        columns = [col[1] for col in cursor.fetchall()]

        # If the table still has an auto-increment id column, it means we're migrating
        if 'id' in columns and 'placa' in columns:
            # Create backup of original data
            cursor.execute("""
            CREATE TEMPORARY TABLE vehiculos_backup AS
            SELECT id, placa, marca, modelo, anio, cliente_id FROM vehiculos
            """)

            # Drop the original table
            cursor.execute("DROP TABLE vehiculos")

            # Recreate with placa as primary key
            cursor.execute("""
            CREATE TABLE vehiculos (
                placa TEXT PRIMARY KEY,
                marca TEXT,
                modelo TEXT,
                anio INTEGER,
                cliente_id INTEGER,
                FOREIGN KEY(cliente_id) REFERENCES clientes(id)
            )
            """)

            # Insert data using placa as the primary key
            cursor.execute("""
            INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id)
            SELECT placa, marca, modelo, anio, cliente_id FROM vehiculos_backup
            """)

    # Migrate clientes table - remove telefono column if it exists
    if 'clientes' in existing_tables:
        cursor.execute("PRAGMA table_info(clientes)")
        columns = [column[1] for column in cursor.fetchall()]

        if 'telefono' in columns:
            # Backup phone data before removing the column
            cursor.execute("""
            INSERT INTO telefonos (telefono, cliente_id, tipo)
            SELECT telefono, id, 'cliente'
            FROM clientes
            WHERE telefono IS NOT NULL AND telefono != ''
            """)

            # Create backup of clientes data without telefono
            cursor.execute("""
            CREATE TEMPORARY TABLE clientes_backup AS
            SELECT id, nombre, direccion FROM clientes
            """)

            # Drop the original clientes table
            cursor.execute("DROP TABLE clientes")

            # Recreate clientes table without telefono
            cursor.execute("""
            CREATE TABLE clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                direccion TEXT
            )
            """)

            # Insert data back
            cursor.execute("""
            INSERT INTO clientes (id, nombre, direccion)
            SELECT id, nombre, direccion FROM clientes_backup
            """)

    # Migrate empleados table - remove telefono column if it exists
    if 'empleados' in existing_tables:
        cursor.execute("PRAGMA table_info(empleados)")
        columns = [column[1] for column in cursor.fetchall()]

        if 'telefono' in columns:
            # Backup phone data before removing the column
            cursor.execute("""
            INSERT INTO telefonos (telefono, empleado_id, tipo)
            SELECT telefono, id, 'empleado'
            FROM empleados
            WHERE telefono IS NOT NULL AND telefono != ''
            """)

            # Create backup of empleados data without telefono
            cursor.execute("""
            CREATE TEMPORARY TABLE empleados_backup AS
            SELECT id, nombre, especialidad FROM empleados
            """)

            # Drop the original empleados table
            cursor.execute("DROP TABLE empleados")

            # Recreate empleados table without telefono
            cursor.execute("""
            CREATE TABLE empleados (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                especialidad TEXT
            )
            """)

            # Insert data back
            cursor.execute("""
            INSERT INTO empleados (id, nombre, especialidad)
            SELECT id, nombre, especialidad FROM empleados_backup
            """)

    # Migrate servicios table - update foreign key to use placa instead of id
    if 'servicios' in existing_tables:
        cursor.execute("PRAGMA table_info(servicios)")
        columns = [col[1] for col in cursor.fetchall()]

        if 'vehiculo_id' in columns and 'vehiculo_placa' not in columns:
            # Create backup of servicios data
            cursor.execute("""
            CREATE TEMPORARY TABLE servicios_backup AS
            SELECT id, descripcion, costo, fecha, vehiculo_id, empleado_id FROM servicios
            """)

            # Drop the original servicios table
            cursor.execute("DROP TABLE servicios")

            # Recreate servicios table with new foreign key reference
            cursor.execute("""
            CREATE TABLE servicios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descripcion TEXT NOT NULL,
                costo REAL,
                fecha TEXT,
                vehiculo_placa TEXT,
                empleado_id INTEGER,
                FOREIGN KEY(vehiculo_placa) REFERENCES vehiculos(placa),
                FOREIGN KEY(empleado_id) REFERENCES empleados(id)
            )
            """)

            # Insert data, mapping old vehiculo_id to placa
            # We need to join with the updated vehiculos table
            cursor.execute("""
            INSERT INTO servicios (id, descripcion, costo, fecha, vehiculo_placa, empleado_id)
            SELECT sb.id, sb.descripcion, sb.costo, sb.fecha, v.placa, sb.empleado_id
            FROM servicios_backup sb
            JOIN vehiculos v ON v.cliente_id = (SELECT cliente_id FROM vehiculos_backup vb WHERE vb.id = sb.vehiculo_id)
            """)

            # If some services couldn't be mapped properly, insert them anyway without the vehicle reference
            cursor.execute("""
            INSERT INTO servicios (id, descripcion, costo, fecha, empleado_id)
            SELECT sb.id, sb.descripcion, sb.costo, sb.fecha, sb.empleado_id
            FROM servicios_backup sb
            WHERE NOT EXISTS (
                SELECT 1 FROM servicios s2 WHERE s2.id = sb.id
            )
            """)

    # Mark migration as completed
    cursor.execute("CREATE TABLE migration_completed (completed_at TEXT DEFAULT CURRENT_TIMESTAMP)")

    conn.commit()
    conn.close()


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Create tables with new structure
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        direccion TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vehiculos (
        placa TEXT PRIMARY KEY,
        marca TEXT,
        modelo TEXT,
        anio INTEGER,
        cliente_id INTEGER,
        FOREIGN KEY(cliente_id) REFERENCES clientes(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS empleados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        especialidad TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS telefonos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telefono TEXT NOT NULL,
        cliente_id INTEGER,
        empleado_id INTEGER,
        tipo TEXT DEFAULT 'cliente', -- 'cliente' o 'empleado'
        FOREIGN KEY(cliente_id) REFERENCES clientes(id),
        FOREIGN KEY(empleado_id) REFERENCES empleados(id),
        CHECK ((cliente_id IS NOT NULL AND tipo = 'cliente') OR (empleado_id IS NOT NULL AND tipo = 'empleado'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS servicios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT NOT NULL,
        costo REAL,
        fecha TEXT,
        vehiculo_placa TEXT,
        empleado_id INTEGER,
        FOREIGN KEY(vehiculo_placa) REFERENCES vehiculos(placa),
        FOREIGN KEY(empleado_id) REFERENCES empleados(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS repuestos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT UNIQUE NOT NULL,
        nombre TEXT NOT NULL,
        precio REAL,
        cantidad INTEGER,
        proveedor TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS cotizaciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT NOT NULL,
        cliente_id INTEGER,
        total REAL,
        FOREIGN KEY(cliente_id) REFERENCES clientes(id)
    )
    """)

    # Crear tabla de usuarios
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        rol TEXT NOT NULL,
        password_hash TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Crear tabla de auditoría
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS auditoria (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tabla TEXT NOT NULL,
        accion TEXT NOT NULL,  -- INSERT, UPDATE, DELETE
        registro_id INTEGER,
        fecha_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        usuario TEXT
    )
    """)

    # Crear tabla de registros (logs)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT NOT NULL,
        descripcion TEXT,
        usuario_id INTEGER,
        fecha_hora TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
    )
    """)

    conn.commit()
    conn.close()

    # Now run migration if needed
    migrate_data()

    print("Base de datos inicializada correctamente.")
