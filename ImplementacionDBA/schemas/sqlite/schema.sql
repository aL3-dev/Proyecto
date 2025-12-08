-- Esquema para SQLite (actualizado con tablas adicionales)
-- Tabla de clientes
CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    direccion TEXT,
    telefono TEXT
);

-- Tabla de vehiculos
CREATE TABLE vehiculos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT UNIQUE NOT NULL,
    marca TEXT,
    modelo TEXT,
    anio INTEGER,
    cliente_id INTEGER,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
);

-- Tabla de empleados
CREATE TABLE empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    especialidad TEXT,
    telefono TEXT
);

-- Tabla de servicios
CREATE TABLE servicios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    descripcion TEXT NOT NULL,
    costo REAL,
    fecha TEXT,
    vehiculo_id INTEGER,
    empleado_id INTEGER,
    FOREIGN KEY(vehiculo_id) REFERENCES vehiculos(id),
    FOREIGN KEY(empleado_id) REFERENCES empleados(id)
);

-- Tabla de repuestos
CREATE TABLE repuestos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    precio REAL,
    cantidad INTEGER,
    proveedor TEXT
);

-- Tabla de cotizaciones
CREATE TABLE cotizaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT NOT NULL,
    cliente_id INTEGER,
    total REAL,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
);

-- Tabla de usuarios
CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    rol TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de registros de auditoria
CREATE TABLE registros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT NOT NULL,
    descripcion TEXT,
    usuario_id INTEGER,
    fecha_hora TEXT NOT NULL,
    FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
);

-- Tabla de configuracion del sistema
CREATE TABLE configuracion (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    clave TEXT UNIQUE NOT NULL,
    valor TEXT NOT NULL,
    descripcion TEXT
);

-- Crear indices para mejorar rendimiento
CREATE INDEX idx_vehiculos_cliente_id ON vehiculos(cliente_id);
CREATE INDEX idx_servicios_vehiculo_id ON servicios(vehiculo_id);
CREATE INDEX idx_servicios_empleado_id ON servicios(empleado_id);
CREATE INDEX idx_cotizaciones_cliente_id ON cotizaciones(cliente_id);
CREATE INDEX idx_usuarios_email ON usuarios(email);
CREATE INDEX idx_registros_usuario_id ON registros(usuario_id);
CREATE INDEX idx_registros_fecha_hora ON registros(fecha_hora);