# Expo: Trabajo como DBA en el Sistema de Gestión de Taller Mecánico

## 1. Introducción

Como DBA del sistema de gestión de taller mecánico, me encargué de modernizar la estructura de la base de datos SQLite para cumplir con las mejores prácticas de administración de bases de datos.

## 2. Cambios Principales Implementados

### 2.1 Normalización del campo teléfono
- **Antes**: Clientes y empleados solo podían tener un número telefónico
- **Después**: Se creó una tabla independiente "telefonos" que permite múltiples números por cliente o empleado
- **Beneficio**: Mayor flexibilidad y cumplimiento de las normas de normalización

### 2.2 Clave primaria en vehículos
- **Antes**: La tabla vehiculos usaba un ID autoincrementable
- **Después**: Ahora usa la placa como clave primaria
- **Beneficio**: Mayor semántica y evita duplicidad de placas

## 3. Estructura de la Nueva Base de Datos

### Tablas Principales
- **clientes**: id, nombre, direccion
- **empleados**: id, nombre, especialidad
- **telefonos**: id, telefono, cliente_id, empleado_id, tipo
- **vehiculos**: placa (clave primaria), marca, modelo, anio, cliente_id
- **servicios**: id, descripcion, costo, fecha, vehiculo_placa, empleado_id

## 4. Cumplimiento de Normas DBA

### 4.1 Normalización
- Modelo en 3FN (Tercera Forma Normal)
- Eliminación de dependencias transitivas
- Resolución del problema de campos no atómicos

### 4.2 Seguridad
- Estructura de roles definida (ADMINISTRADOR, USUARIO, INVITADO)
- Validación de entradas en todos los módulos
- Uso de consultas parametrizadas para prevenir inyección SQL
- Almacenamiento seguro de contraseñas con hash
- Autenticación de usuarios implementada

### 4.3 Auditoría y Gobierno de Datos
- Registro de operaciones críticas en tabla de auditoría
- Seguimiento de usuarios y acciones realizadas
- Políticas de seguridad documentadas en el sistema

### 4.4 Documentación
- Diccionario de datos actualizado
- Reporte de normalización completado
- Modelos de datos documentados
- Runbooks de operaciones DBA detallados

## 5. Resultados Obtenidos

- **Mayor flexibilidad**: Ahora clientes y empleados pueden tener múltiples teléfonos
- **Mejor integridad**: La placa como clave primaria mejora la consistencia
- **Cumplimiento**: Se alcanzaron las normas de normalización requeridas
- **Escalabilidad**: La estructura permite crecer sin problemas de diseño

## 6. Conclusión

El sistema ahora cuenta con una base de datos optimizada, segura y cumpliendo con las normas de administración de bases de datos. La estructura permite futuras expansiones y mantiene la integridad de la información.