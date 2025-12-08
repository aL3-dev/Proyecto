-- Vistas para SQL Server (actualizado con nuevas tablas)
-- Vista para mostrar informacion detallada de servicios con vehiculo y empleado
CREATE VIEW vista_servicios_detalle AS
SELECT 
    s.id,
    s.descripcion,
    s.costo,
    s.fecha,
    v.placa AS vehiculo_placa,
    v.marca AS vehiculo_marca,
    v.modelo AS vehiculo_modelo,
    e.nombre AS empleado_nombre,
    e.especialidad AS empleado_especialidad,
    c.nombre AS cliente_nombre
FROM servicios s
JOIN vehiculos v ON s.vehiculo_id = v.id
JOIN empleados e ON s.empleado_id = e.id
JOIN clientes c ON v.cliente_id = c.id;

-- Vista para mostrar vehiculos con su propietario
CREATE VIEW vista_vehiculos_cliente AS
SELECT 
    v.id,
    v.placa,
    v.marca,
    v.modelo,
    v.anio,
    c.nombre AS cliente_nombre,
    c.direccion AS cliente_direccion,
    c.telefono AS cliente_telefono
FROM vehiculos v
JOIN clientes c ON v.cliente_id = c.id;

-- Vista para mostrar cotizaciones con detalle de cliente
CREATE VIEW vista_cotizaciones_cliente AS
SELECT 
    co.id,
    co.fecha,
    co.total,
    c.nombre AS cliente_nombre,
    c.direccion AS cliente_direccion,
    c.telefono AS cliente_telefono
FROM cotizaciones co
JOIN clientes c ON co.cliente_id = c.id;

-- Vista para mostrar usuarios con sus registros
CREATE VIEW vista_usuarios_registros AS
SELECT 
    u.id,
    u.nombre,
    u.email,
    u.rol,
    r.tipo AS ultimo_registro_tipo,
    r.descripcion AS ultimo_registro_descripcion,
    r.fecha_hora AS ultimo_registro_fecha
FROM usuarios u
LEFT JOIN registros r ON u.id = r.usuario_id
WHERE r.fecha_hora = (
    SELECT MAX(fecha_hora) 
    FROM registros 
    WHERE usuario_id = u.id
) OR r.fecha_hora IS NULL;