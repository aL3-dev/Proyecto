-- Datos de inicializacion adicionales para SQLite
-- Usuarios con roles
INSERT INTO usuarios (nombre, email, rol, password_hash) VALUES 
('Admin Principal', 'admin@taller.com', 'ADMINISTRADOR', 'hashed_password_1'),
('Empleado 1', 'empleado1@taller.com', 'USUARIO', 'hashed_password_2'),
('Empleado 2', 'empleado2@taller.com', 'USUARIO', 'hashed_password_3');

-- Registros/Movimientos
INSERT INTO registros (tipo, descripcion, usuario_id, fecha_hora) VALUES 
('INGRESO', 'Inicio de sesion de admin', 1, '2025-09-01 08:00:00'),
('INGRESO', 'Inicio de sesion de empleado1', 2, '2025-09-01 08:15:00'),
('PROCESO', 'Actualizacion de datos de cliente', 2, '2025-09-01 09:30:00');

-- Configuracion del sistema
INSERT INTO configuracion (clave, valor, descripcion) VALUES 
('IMPUESTO_VENTA', '0.13', 'Porcentaje de impuesto para ventas'),
('HORA_APERTURA', '08:00', 'Hora de apertura del taller'),
('HORA_CIERRE', '18:00', 'Hora de cierre del taller'),
('DIAS_LABORALES', 'Lunes a Viernes', 'Dias de operacion del taller');