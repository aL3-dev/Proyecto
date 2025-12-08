# Modelo de Datos del Sistema de Gestion de Taller Mecanico

## Descripcion General

El sistema de gestion de taller mecanico esta disenado para administrar eficientemente la informacion relacionada con clientes, vehiculos, empleados, servicios, repuestos y cotizaciones.

## Entidades y Atributos

### Clientes
- id: Identificador unico del cliente (Entero, Clave Primaria)
- nombre: Nombre del cliente (Texto, Requerido)
- direccion: Direccion del cliente (Texto)

### Telefonos
- id: Identificador unico del telefono (Entero, Clave Primaria)
- telefono: Numero de telefono (Texto, Requerido)
- cliente_id: Referencia al cliente (Entero, Clave Foranea, Opcional)
- empleado_id: Referencia al empleado (Entero, Clave Foranea, Opcional)
- tipo: Tipo de telefono (Texto, Valores permitidos: cliente, empleado)

### Vehiculos
- placa: Placa del vehiculo (Texto, Clave Primaria, Unico, Requerido)
- marca: Marca del vehiculo (Texto)
- modelo: Modelo del vehiculo (Texto)
- anio: Anio del vehiculo (Entero)
- cliente_id: Referencia al cliente propietario (Entero, Clave Foranea)

### Empleados
- id: Identificador unico del empleado (Entero, Clave Primaria)
- nombre: Nombre del empleado (Texto, Requerido)
- especialidad: Especialidad del empleado (Texto)

### Servicios
- id: Identificador unico del servicio (Entero, Clave Primaria)
- descripcion: Descripcion del servicio realizado (Texto, Requerido)
- costo: Costo del servicio (Real)
- fecha: Fecha del servicio (Texto)
- vehiculo_placa: Referencia al vehiculo por placa (Texto, Clave Foranea)
- empleado_id: Referencia al empleado (Entero, Clave Foranea)

### Repuestos
- id: Identificador unico del repuesto (Entero, Clave Primaria)
- codigo: Codigo del repuesto (Texto, Unico, Requerido)
- nombre: Nombre del repuesto (Texto, Requerido)
- precio: Precio del repuesto (Real)
- cantidad: Cantidad en inventario (Entero)
- proveedor: Proveedor del repuesto (Texto)

### Cotizaciones
- id: Identificador unico de la cotizacion (Entero, Clave Primaria)
- fecha: Fecha de la cotizacion (Texto, Requerido)
- cliente_id: Referencia al cliente (Entero, Clave Foranea)
- total: Monto total de la cotizacion (Real)

## Relaciones

1. Un cliente puede tener varios telefonos (1 a N)
2. Un empleado puede tener varios telefonos (1 a N)
3. Un cliente puede tener varios vehiculos (1 a N)
4. Un vehiculo pertenece a un cliente (N a 1)
5. Un vehiculo puede tener varios servicios (1 a N)
6. Un servicio esta asociado a un vehiculo (N a 1)
7. Un empleado puede realizar varios servicios (1 a N)
8. Un servicio es realizado por un empleado (N a 1)
9. Un cliente puede tener varias cotizaciones (1 a N)
10. Una cotizacion pertenece a un cliente (N a 1)

## Reglas de Negocio

1. Todo cliente debe tener un nombre
2. Toda placa de vehiculo debe ser unica y es clave primaria
3. Todo servicio debe tener una descripcion
4. Todo repuesto debe tener un codigo unico y nombre
5. Toda cotizacion debe tener una fecha
6. El telefono debe estar asociado a un cliente o empleado, pero no a ambos