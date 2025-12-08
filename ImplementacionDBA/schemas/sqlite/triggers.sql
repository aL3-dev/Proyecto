-- Triggers para SQLite (actualizado con nuevas tablas)
-- Trigger para auditoria de inserciones en clientes
CREATE TRIGGER tr_cliente_insert
AFTER INSERT ON clientes
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('clientes', 'INSERT', NEW.id, datetime('now'), COALESCE(NEW.nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de actualizaciones en clientes
CREATE TRIGGER tr_cliente_update
AFTER UPDATE ON clientes
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('clientes', 'UPDATE', NEW.id, datetime('now'), COALESCE(NEW.nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de eliminaciones en clientes
CREATE TRIGGER tr_cliente_delete
AFTER DELETE ON clientes
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('clientes', 'DELETE', OLD.id, datetime('now'), COALESCE(OLD.nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de inserciones en usuarios
CREATE TRIGGER tr_usuario_insert
AFTER INSERT ON usuarios
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('usuarios', 'INSERT', NEW.id, datetime('now'), NEW.nombre);
END;

-- Trigger para auditoria de actualizaciones en usuarios
CREATE TRIGGER tr_usuario_update
AFTER UPDATE ON usuarios
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('usuarios', 'UPDATE', NEW.id, datetime('now'), NEW.nombre);
END;

-- Trigger para auditoria de eliminaciones en usuarios
CREATE TRIGGER tr_usuario_delete
AFTER DELETE ON usuarios
BEGIN
    INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario)
    VALUES ('usuarios', 'DELETE', OLD.id, datetime('now'), OLD.nombre);
END;

-- Tabla de auditoria
CREATE TABLE IF NOT EXISTS auditoria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tabla TEXT NOT NULL,
    accion TEXT NOT NULL, -- INSERT, UPDATE, DELETE
    registro_id INTEGER,
    fecha_hora TEXT NOT NULL,
    usuario TEXT
);