import sqlite3

# Conectar a la base de datos
conn = sqlite3.connect('database/taller.db')
cursor = conn.cursor()

print("=== REVISIÓN COMPLETA DEL ESQUEMA DE LA BASE DE DATOS ===\n")

# Obtener todas las tablas
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [row[0] for row in cursor.fetchall() if row[0] != 'sqlite_sequence']

print("1. LISTADO DE TABLAS:")
for table in tables:
    print(f"   - {table}")

print("\n2. ESTRUCTURA DETALLADA DE CADA TABLA:")

for table in tables:
    print(f"\n   --- Tabla: {table} ---")
    
    # Obtener la definición de la tabla
    cursor.execute(f"SELECT sql FROM sqlite_master WHERE type='table' AND name='{table}';")
    create_sql = cursor.fetchone()[0]
    print(f"   Estructura SQL: {create_sql}")
    
    # Obtener información sobre columnas
    cursor.execute(f"PRAGMA table_info({table});")
    columns = cursor.fetchall()
    print("   Columnas:")
    for col in columns:
        cid, name, col_type, notnull, default_value, pk = col
        print(f"     - {name}: {col_type} {'NOT NULL' if notnull else 'NULL'} {'PRIMARY KEY' if pk else ''}")
    
    # Contar registros
    cursor.execute(f"SELECT COUNT(*) FROM {table};")
    count = cursor.fetchone()[0]
    print(f"   Total de registros: {count}")
    
    # Mostrar un ejemplo si hay registros
    if count > 0:
        cursor.execute(f"SELECT * FROM {table} LIMIT 1;")
        example = cursor.fetchone()
        print(f"   Ejemplo de registro: {example}")

# Verificar claves foráneas si están habilitadas
cursor.execute("PRAGMA foreign_keys;")
fk_enabled = cursor.fetchone()[0]
print(f"\n3. CLAVES FORÁNEAS ESTÁN {'HABILITADAS' if fk_enabled else 'DESHABILITADAS'}")

print("\n4. RELACIONES ENTRE TABLAS:")
print("   - vehiculos.cliente_id -> clientes.id")
print("   - servicios.vehiculo_id -> vehiculos.id")  
print("   - servicios.empleado_id -> empleados.id")
print("   - cotizaciones.cliente_id -> clientes.id")

conn.close()

print("\n=== FIN DE LA REVISIÓN DEL ESQUEMA ===")