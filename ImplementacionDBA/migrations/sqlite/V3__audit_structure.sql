-- V3__audit_structure.sql
-- Este script agrega la estructura de auditoria al sistema

-- Tabla de auditoria
CREATE TABLE auditoria (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tabla TEXT NOT NULL,
    accion TEXT NOT NULL, -- INSERT, UPDATE, DELETE
    registro_id INTEGER,
    fecha_hora TEXT NOT NULL,
    usuario TEXT
);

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