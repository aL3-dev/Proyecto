-- Datos de inicializacion para SQL Server
-- Insertar clientes
INSERT INTO clientes (nombre, direccion, telefono) VALUES 
('Juan Perez', 'Av. Cívica Nº 123', '70451234'),
('Maria Lopez', 'Calle Soria Galvarro Nº 456', '76451234'),
('Carlos Mamani', 'Zona Norte, Oruro', '72458963'),
('Ana Quispe', 'Calle Pagador Nº 321', '75459631'),
('Luis Gutierrez', 'Urbanización Huajara', '79456321');

-- Insertar vehiculos
INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id) VALUES 
('ORU-1234', 'Toyota', 'Corolla', 2015, 1),
('ORU-5678', 'Nissan', 'Sentra', 2018, 2),
('ORU-9012', 'Suzuki', 'Swift', 2020, 3),
('ORU-3456', 'Hyundai', 'Accent', 2017, 4),
('ORU-7890', 'Chevrolet', 'Aveo', 2016, 5);

-- Insertar empleados
INSERT INTO empleados (nombre, especialidad, telefono) VALUES 
('Miguel Fernandez', 'Mecánico de motor', '70123456'),
('Rosa Choque', 'Electricista automotriz', '71123456'),
('Pedro Condori', 'Mecánico general', '72123456');

-- Insertar servicios
INSERT INTO servicios (descripcion, costo, fecha, vehiculo_id, empleado_id) VALUES 
('Reparación de motor', 1500.00, '2025-09-01', 1, 1),
('Mantenimiento eléctrico', 800.00, '2025-09-03', 2, 2),
('Cambio de bujías', 300.00, '2025-09-05', 3, 3),
('Revisión sistema de frenos', 600.00, '2025-09-07', 4, 1),
('Reparación alternador', 950.00, '2025-09-09', 5, 2);

-- Insertar repuestos
INSERT INTO repuestos (codigo, nombre, precio, cantidad, proveedor) VALUES 
('REP-001', 'Filtro de aceite', 50.00, 30, 'Repuestos Andinos'),
('REP-002', 'Bujía NGK', 40.00, 50, 'Electro Auto Oruro'),
('REP-003', 'Batería 12V', 700.00, 10, 'Autopartes Quispe'),
('REP-004', 'Pastillas de freno', 250.00, 20, 'Importadora Mamani'),
('REP-005', 'Alternador', 1200.00, 5, 'Repuestos Uyuni');

-- Insertar cotizaciones
INSERT INTO cotizaciones (fecha, cliente_id, total) VALUES 
('2025-09-02', 1, 1850.00),
('2025-09-04', 2, 900.00),
('2025-09-06', 3, 350.00),
('2025-09-08', 4, 600.00),
('2025-09-10', 5, 2200.00);