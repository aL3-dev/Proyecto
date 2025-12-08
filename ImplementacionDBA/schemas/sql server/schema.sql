-- Esquema para SQL Server (actualizado con tablas adicionales)
-- Tabla de clientes
CREATE TABLE clientes (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(255) NOT NULL,
    direccion NVARCHAR(255),
    telefono NVARCHAR(20)
);

-- Tabla de vehiculos
CREATE TABLE vehiculos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    placa NVARCHAR(20) UNIQUE NOT NULL,
    marca NVARCHAR(100),
    modelo NVARCHAR(100),
    anio INT,
    cliente_id INT,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
);

-- Tabla de empleados
CREATE TABLE empleados (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(255) NOT NULL,
    especialidad NVARCHAR(100),
    telefono NVARCHAR(20)
);

-- Tabla de servicios
CREATE TABLE servicios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    descripcion NVARCHAR(500) NOT NULL,
    costo DECIMAL(10,2),
    fecha DATETIME,
    vehiculo_id INT,
    empleado_id INT,
    FOREIGN KEY(vehiculo_id) REFERENCES vehiculos(id),
    FOREIGN KEY(empleado_id) REFERENCES empleados(id)
);

-- Tabla de repuestos
CREATE TABLE repuestos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    codigo NVARCHAR(50) UNIQUE NOT NULL,
    nombre NVARCHAR(255) NOT NULL,
    precio DECIMAL(10,2),
    cantidad INT,
    proveedor NVARCHAR(255)
);

-- Tabla de cotizaciones
CREATE TABLE cotizaciones (
    id INT IDENTITY(1,1) PRIMARY KEY,
    fecha DATETIME NOT NULL,
    cliente_id INT,
    total DECIMAL(10,2),
    FOREIGN KEY(cliente_id) REFERENCES clientes(id)
);

-- Tabla de usuarios
CREATE TABLE usuarios (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nombre NVARCHAR(255) NOT NULL,
    email NVARCHAR(255) UNIQUE NOT NULL,
    rol NVARCHAR(50) NOT NULL,
    password_hash NVARCHAR(255) NOT NULL,
    created_at DATETIME DEFAULT GETDATE()
);

-- Tabla de registros de auditoria
CREATE TABLE registros (
    id INT IDENTITY(1,1) PRIMARY KEY,
    tipo NVARCHAR(50) NOT NULL,
    descripcion NVARCHAR(500),
    usuario_id INT,
    fecha_hora DATETIME NOT NULL,
    FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
);

-- Tabla de configuracion del sistema
CREATE TABLE configuracion (
    id INT IDENTITY(1,1) PRIMARY KEY,
    clave NVARCHAR(100) UNIQUE NOT NULL,
    valor NVARCHAR(500) NOT NULL,
    descripcion NVARCHAR(500)
);

-- Crear indices para mejorar rendimiento
CREATE INDEX idx_vehiculos_cliente_id ON vehiculos(cliente_id);
CREATE INDEX idx_servicios_vehiculo_id ON servicios(vehiculo_id);
CREATE INDEX idx_servicios_empleado_id ON servicios(empleado_id);
CREATE INDEX idx_cotizaciones_cliente_id ON cotizaciones(cliente_id);
CREATE INDEX idx_usuarios_email ON usuarios(email);
CREATE INDEX idx_registros_usuario_id ON registros(usuario_id);
CREATE INDEX idx_registros_fecha_hora ON registros(fecha_hora);