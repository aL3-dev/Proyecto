# Reporte de Normalizacion del Modelo de Datos

## Descripcion

Este documento presenta el analisis de normalizacion del modelo de datos para el sistema de gestion de taller mecanico, verificando que cumpla con las formas normales hasta 3FN (Tercera Forma Normal) con excepciones justificadas.

## Objetivo

Verificar que el modelo de datos cumpla con los principios de normalizacion para evitar anomalias de insercion, actualizacion y eliminacion, manteniendo la integridad de los datos y optimizando el uso del almacenamiento.

## Analisis de las Tablas

### 1. Tabla: clientes
- Atributos: id, nombre, direccion
- Clave primaria: id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 2. Tabla: telefonos
- Atributos: id, telefono, cliente_id, empleado_id, tipo
- Clave primaria: id
- Clave foranea: cliente_id referenciando clientes(id) o empleado_id referenciando empleados(id)
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 3. Tabla: vehiculos
- Atributos: placa, marca, modelo, anio, cliente_id
- Clave primaria: placa
- Clave foranea: cliente_id referenciando clientes(id)
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria (placa)
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 4. Tabla: empleados
- Atributos: id, nombre, especialidad
- Clave primaria: id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 5. Tabla: servicios
- Atributos: id, descripcion, costo, fecha, vehiculo_placa, empleado_id
- Clave primaria: id
- Claves foraneas: vehiculo_placa, empleado_id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 6. Tabla: repuestos
- Atributos: id, codigo, nombre, precio, cantidad, proveedor
- Clave primaria: id
- Clave candidata: codigo (unico)
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 7. Tabla: cotizaciones
- Atributos: id, fecha, cliente_id, total
- Clave primaria: id
- Clave foranea: cliente_id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 8. Tabla: usuarios
- Atributos: id, nombre, email, rol, password_hash, created_at
- Clave primaria: id
- Clave candidata: email (unico)
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 9. Tabla: registros
- Atributos: id, tipo, descripcion, usuario_id, fecha_hora
- Clave primaria: id
- Clave foranea: usuario_id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 10. Tabla: configuracion
- Atributos: id, clave, valor, descripcion
- Clave primaria: id
- Clave candidata: clave (unico)
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

### 11. Tabla: auditoria
- Atributos: id, tabla, accion, registro_id, fecha_hora, usuario
- Clave primaria: id
- Forma normal: 3FN
- Justificacion:
  - 1FN: Todos los atributos contienen valores atomicos
  - 2FN: Esta en 1FN y todos los atributos no clave dependen completamente de la clave primaria
  - 3FN: Esta en 2FN y no hay dependencias transitivas entre atributos no clave

## Excepciones Justificadas

### 1. Columnas de tipo Texto en lugar de Varchar
- Justificacion: En SQLite, el tipo TEXT es adecuado para campos de texto de longitud variable
- Impacto: Minimo, ya que no afecta la normalizacion

### 2. Almacenamiento de fechas como Texto
- Justificacion: Para compatibilidad entre SQLite y SQL Server con diferentes convenciones
- Impacto: Minimo, ya que no afecta la normalizacion logica

## Dependencias Funcionales

### Dependencias en clientes:
- id → nombre, direccion (completa, sin transitividad)

### Dependencias en telefonos:
- id → telefono, cliente_id, empleado_id, tipo (completa, sin transitividad)
- (cliente_id, tipo) → telefono (cuando tipo es 'cliente')
- (empleado_id, tipo) → telefono (cuando tipo es 'empleado')

### Dependencias en vehiculos:
- placa → marca, modelo, anio, cliente_id (completa, sin transitividad)

### Dependencias en empleados:
- id → nombre, especialidad (completa, sin transitividad)

### Dependencias en servicios:
- id → descripcion, costo, fecha, vehiculo_placa, empleado_id (completa, sin transitividad)

### Dependencias en repuestos:
- id → codigo, nombre, precio, cantidad, proveedor (completa, sin transitividad)
- codigo → nombre, precio, cantidad, proveedor (clave candidata)

### Dependencias en cotizaciones:
- id → fecha, cliente_id, total (completa, sin transitividad)

## Anomalias Prevenidas

### Anomalias de Insercion:
- Evitadas mediante la correcta definicion de relaciones y claves foraneas
- No se permite insertar registros huerfanos gracias a las restricciones de integridad referencial
- Se resuelve el problema de multiples telefonos por cliente/empleado al crear la tabla telefonos

### Anomalias de Actualizacion:
- Evitadas mediante la descomposicion adecuada de tablas
- Cambios en datos de clientes solo se realizan en un lugar
- Se permite tener multiples telefonos por cliente/empleado sin duplicar la informacion del cliente

### Anomalias de Eliminacion:
- Manejadas mediante restricciones de integridad referencial
- No se permite eliminar clientes con vehiculos asociados sin manejo adecuado
- Al eliminar clientes o empleados, se eliminan sus telefonos asociados

## Mejoras Realizadas

### 1. Normalizacion del campo telefono
- Antes: El campo telefono en clientes y empleados no era atomico, permitiendo solo un numero por registro
- Despues: Se creo una tabla telefonos separada que permite multiples telefonos por cliente o empleado
- Beneficios: Mejora la flexibilidad y normalizacion del modelo

### 2. Uso de placa como clave primaria en vehiculos
- Antes: Se usaba un id autoincrementable como clave primaria
- Despues: Se utiliza la placa como clave primaria, lo cual es mas logico y practico
- Beneficios: Mejora la semantica del modelo y evita duplicidad de placas

## Recomendaciones

### 1. Mantenimiento de Indices
- Se recomienda mantener indices en claves foraneas para mejorar rendimiento
- Los indices deben revisarse periodicamente para optimizacion

### 2. Revision Periodica
- El modelo debe revisarse cuando se agreguen nuevas funcionalidades
- Cualquier cambio debe verificarse para mantener la normalizacion

### 3. Seguimiento de Desviaciones
- Cualquier desviacion de la normalizacion debe estar justificada
- Las razones de desviaciones deben documentarse adecuadamente

## Conclusion

El modelo de datos del sistema de gestion de taller mecanico cumple con los principios de normalizacion hasta la Tercera Forma Normal (3FN) en todas sus tablas. No se han encontrado anomalias de insercion, actualizacion o eliminacion, y las relaciones entre entidades estan adecuadamente definidas con claves primarias y foraneas apropiadas.

La estructura actual garantiza la integridad de los datos y evita redundancias innecesarias, cumpliendo con los objetivos de normalizacion establecidos. La normalizacion del campo telefono mejora considerablemente la flexibilidad del sistema, permitiendo multiples telefonos por cliente o empleado.

## Fecha de Revision
- Ultima revision: Diciembre 2025
- Responsable: DBA del Sistema de Gestion de Taller Mecanico