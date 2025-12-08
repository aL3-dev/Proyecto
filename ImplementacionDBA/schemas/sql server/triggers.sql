-- Triggers para SQL Server (actualizado con nuevas tablas)
-- Crear tabla de auditoria
CREATE TABLE auditoria (
    id INT IDENTITY(1,1) PRIMARY KEY,
    tabla NVARCHAR(50) NOT NULL,
    accion NVARCHAR(20) NOT NULL, -- INSERT, UPDATE, DELETE
    registro_id INT,
    fecha_hora DATETIME NOT NULL DEFAULT GETDATE(),
    usuario NVARCHAR(255)
);

-- Trigger para auditoria de inserciones en clientes
CREATE TRIGGER tr_cliente_insert
ON clientes
FOR INSERT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM inserted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('clientes', 'INSERT', SCOPE_IDENTITY(), COALESCE(@nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de actualizaciones en clientes
CREATE TRIGGER tr_cliente_update
ON clientes
FOR UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM inserted;
    DECLARE @id INT;
    SELECT @id = id FROM inserted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('clientes', 'UPDATE', @id, COALESCE(@nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de eliminaciones en clientes
CREATE TRIGGER tr_cliente_delete
ON clientes
FOR DELETE
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM deleted;
    DECLARE @id INT;
    SELECT @id = id FROM deleted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('clientes', 'DELETE', @id, COALESCE(@nombre, 'SIN NOMBRE'));
END;

-- Trigger para auditoria de inserciones en usuarios
CREATE TRIGGER tr_usuario_insert
ON usuarios
FOR INSERT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM inserted;
    DECLARE @id INT;
    SELECT @id = id FROM inserted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('usuarios', 'INSERT', @id, @nombre);
END;

-- Trigger para auditoria de actualizaciones en usuarios
CREATE TRIGGER tr_usuario_update
ON usuarios
FOR UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM inserted;
    DECLARE @id INT;
    SELECT @id = id FROM inserted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('usuarios', 'UPDATE', @id, @nombre);
END;

-- Trigger para auditoria de eliminaciones en usuarios
CREATE TRIGGER tr_usuario_delete
ON usuarios
FOR DELETE
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @nombre NVARCHAR(255);
    SELECT @nombre = nombre FROM deleted;
    DECLARE @id INT;
    SELECT @id = id FROM deleted;
    INSERT INTO auditoria (tabla, accion, registro_id, usuario)
    VALUES ('usuarios', 'DELETE', @id, @nombre);
END;