from database.conexion import get_connection

def seed_db():
    conn = get_connection()
    cursor = conn.cursor()

    # --- Clientes ---
    clientes = [
        ("Juan Pérez", "Av. Cívica Nº 123", "70451234"),
        ("María López", "Calle Soria Galvarro Nº 456", "76451234"),
        ("Carlos Mamani", "Zona Norte, Oruro", "72458963"),
        ("Ana Quispe", "Calle Pagador Nº 321", "75459631"),
        ("Luis Gutiérrez", "Urbanización Huajara", "79456321"),
    ]
    cursor.executemany("INSERT INTO clientes (nombre, direccion, telefono) VALUES (?, ?, ?)", clientes)

    # --- Vehículos ---
    vehiculos = [
        ("ORU-1234", "Toyota", "Corolla", 2015, 1),
        ("ORU-5678", "Nissan", "Sentra", 2018, 2),
        ("ORU-9012", "Suzuki", "Swift", 2020, 3),
        ("ORU-3456", "Hyundai", "Accent", 2017, 4),
        ("ORU-7890", "Chevrolet", "Aveo", 2016, 5),
    ]
    cursor.executemany("INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id) VALUES (?, ?, ?, ?, ?)", vehiculos)

    # --- Empleados ---
    empleados = [
        ("Miguel Fernández", "Mecánico de motor", "70123456"),
        ("Rosa Choque", "Electricista automotriz", "71123456"),
        ("Pedro Condori", "Mecánico general", "72123456"),
    ]
    cursor.executemany("INSERT INTO empleados (nombre, especialidad, telefono) VALUES (?, ?, ?)", empleados)

    # --- Servicios ---
    servicios = [
        ("Reparación de motor", 1500.0, "2025-09-01", 1, 1),
        ("Mantenimiento eléctrico", 800.0, "2025-09-03", 2, 2),
        ("Cambio de bujías", 300.0, "2025-09-05", 3, 3),
        ("Revisión sistema de frenos", 600.0, "2025-09-07", 4, 1),
        ("Reparación alternador", 950.0, "2025-09-09", 5, 2),
    ]
    cursor.executemany("""
        INSERT INTO servicios (descripcion, costo, fecha, vehiculo_id, empleado_id)
        VALUES (?, ?, ?, ?, ?)
    """, servicios)

    # --- Repuestos ---
    repuestos = [
        ("REP-001", "Filtro de aceite", 50.0, 30, "Repuestos Andinos"),
        ("REP-002", "Bujía NGK", 40.0, 50, "Electro Auto Oruro"),
        ("REP-003", "Batería 12V", 700.0, 10, "Autopartes Quispe"),
        ("REP-004", "Pastillas de freno", 250.0, 20, "Importadora Mamani"),
        ("REP-005", "Alternador", 1200.0, 5, "Repuestos Uyuni"),
    ]
    cursor.executemany("INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor) VALUES (?, ?, ?, ?, ?)", repuestos)

    # --- Cotizaciones ---
    cotizaciones = [
        ("2025-09-02", 1, 1850.0),
        ("2025-09-04", 2, 900.0),
        ("2025-09-06", 3, 350.0),
        ("2025-09-08", 4, 600.0),
        ("2025-09-10", 5, 2200.0),
    ]
    cursor.executemany("INSERT INTO cotizaciones (fecha, cliente_id, total) VALUES (?, ?, ?)", cotizaciones)

    conn.commit()
    conn.close()
    print("Datos de prueba insertados correctamente.")

if __name__ == "__main__":
    seed_db()
