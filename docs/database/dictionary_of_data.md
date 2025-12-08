# Diccionario de Datos del Sistema de Gestion de Taller Mecanico

## Tabla: clientes
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico del cliente |
| nombre | Texto | - | Si | No | Nombre del cliente |
| direccion | Texto | - | No | No | Direccion del cliente |

## Tabla: telefonos
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico del telefono |
| telefono | Texto | - | Si | No | Numero de telefono |
| cliente_id | Entero | - | No | No | Referencia al cliente |
| empleado_id | Entero | - | No | No | Referencia al empleado |
| tipo | Texto | - | No | No | Tipo de telefono (cliente o empleado) |

## Tabla: vehiculos
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| placa | Texto | - | Si | Si | Placa del vehiculo (Clave Primaria) |
| marca | Texto | - | No | No | Marca del vehiculo |
| modelo | Texto | - | No | No | Modelo del vehiculo |
| anio | Entero | - | No | No | Anio del vehiculo |
| cliente_id | Entero | - | No | No | Referencia al cliente propietario |

## Tabla: empleados
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico del empleado |
| nombre | Texto | - | Si | No | Nombre del empleado |
| especialidad | Texto | - | No | No | Especialidad del empleado |

## Tabla: servicios
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico del servicio |
| descripcion | Texto | - | Si | No | Descripcion del servicio realizado |
| costo | Real | - | No | No | Costo del servicio |
| fecha | Texto | - | No | No | Fecha del servicio |
| vehiculo_placa | Texto | - | No | No | Referencia al vehiculo por placa |
| empleado_id | Entero | - | No | No | Referencia al empleado |

## Tabla: repuestos
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico del repuesto |
| codigo | Texto | - | Si | Si | Codigo del repuesto |
| nombre | Texto | - | Si | No | Nombre del repuesto |
| precio | Real | - | No | No | Precio del repuesto |
| cantidad | Entero | - | No | No | Cantidad en inventario |
| proveedor | Texto | - | No | No | Proveedor del repuesto |

## Tabla: cotizaciones
| Campo | Tipo | Longitud | Requerido | Unico | Descripcion |
|-------|------|----------|-----------|-------|-------------|
| id | Entero | - | Si | Si | Identificador unico de la cotizacion |
| fecha | Texto | - | Si | No | Fecha de la cotizacion |
| cliente_id | Entero | - | No | No | Referencia al cliente |
| total | Real | - | No | No | Monto total de la cotizacion |