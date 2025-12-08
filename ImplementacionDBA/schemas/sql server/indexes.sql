-- Indices para SQL Server (actualizado con nuevas tablas)
-- Indices en tablas base
CREATE INDEX idx_clientes_nombre ON clientes(nombre);

CREATE INDEX idx_vehiculos_placa ON vehiculos(placa);
CREATE INDEX idx_vehiculos_cliente_id ON vehiculos(cliente_id);

CREATE INDEX idx_empleados_nombre ON empleados(nombre);
CREATE INDEX idx_empleados_especialidad ON empleados(especialidad);

CREATE INDEX idx_servicios_fecha ON servicios(fecha);
CREATE INDEX idx_servicios_vehiculo_id ON servicios(vehiculo_id);
CREATE INDEX idx_servicios_empleado_id ON servicios(empleado_id);

CREATE INDEX idx_repuestos_codigo ON repuestos(codigo);
CREATE INDEX idx_repuestos_nombre ON repuestos(nombre);

CREATE INDEX idx_cotizaciones_fecha ON cotizaciones(fecha);
CREATE INDEX idx_cotizaciones_cliente_id ON cotizaciones(cliente_id);

-- Indices en nuevas tablas
CREATE INDEX idx_usuarios_email ON usuarios(email);
CREATE INDEX idx_usuarios_rol ON usuarios(rol);
CREATE INDEX idx_registros_usuario_id ON registros(usuario_id);
CREATE INDEX idx_registros_tipo ON registros(tipo);
CREATE INDEX idx_registros_fecha_hora ON registros(fecha_hora);
CREATE INDEX idx_configuracion_clave ON configuracion(clave);