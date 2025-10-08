from database.conexion import get_connection

def reset_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        DELETE FROM clientes;
        DELETE FROM vehiculos;
        DELETE FROM empleados;
        DELETE FROM servicios;
        DELETE FROM repuestos;
        DELETE FROM cotizaciones;
        DELETE FROM sqlite_sequence;
    """)

    conn.commit()
    conn.close()
    print("Base de datos reiniciada correctamente.")

if __name__ == "__main__":
    reset_db()
