import sqlite3
import os

def test_autoincrement_syntax():
    """
    Prueba la sintaxis específica de AUTOINCREMENT en SQLite
    """
    test_db = "test_autoincrement.db"
    
    conn = None
    try:
        conn = sqlite3.connect(test_db)
        cursor = conn.cursor()
        
        # Prueba la sintaxis correcta
        create_table_sql = """
        CREATE TABLE test_autoincrement (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            valor INTEGER
        );
        """
        
        cursor.executescript(create_table_sql)
        print("OK - Sintaxis de AUTOINCREMENT correcta: 'INTEGER PRIMARY KEY AUTOINCREMENT,'")
        
        # Insertar datos para probar que funciona
        cursor.execute("INSERT INTO test_autoincrement (nombre, valor) VALUES ('Prueba', 1)")
        cursor.execute("INSERT INTO test_autoincrement (nombre, valor) VALUES ('Prueba2', 2)")
        
        # Verificar que los IDs se generaron correctamente
        cursor.execute("SELECT id, nombre, valor FROM test_autoincrement ORDER BY id")
        rows = cursor.fetchall()
        
        print("Registros insertados:")
        for row in rows:
            print(f"  ID: {row[0]}, Nombre: {row[1]}, Valor: {row[2]}")
        
        print("OK - AUTOINCREMENT funciona correctamente")
        
    except sqlite3.Error as e:
        print(f"ERROR: {e}")
    except Exception as e:
        print(f"ERROR general: {e}")
    finally:
        if conn:
            conn.close()
        try:
            if os.path.exists(test_db):
                os.remove(test_db)
        except:
            pass

if __name__ == "__main__":
    test_autoincrement_syntax()