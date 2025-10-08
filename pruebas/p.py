# prueba_db.py
from database.init_db import init_db
from database.conexion import get_connection

# Inicializar base de datos
init_db()

# Conectar y listar tablas
conn = get_connection()
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tablas = cursor.fetchall()
conn.close()

print("\nTablas creadas en la base de datos:")
for t in tablas:
    print(t['name'])
