# Runbook: Migracion de Base de Datos

## Descripcion
Este runbook describe el procedimiento para migrar la base de datos del sistema de gestion de taller mecanico de SQLite a SQL Server.

## Frecuencia
- Segun sea necesario para implementar en produccion SQL Server
- Durante actualizaciones mayores del sistema
- Cuando se requiera mayor escalabilidad o funcionalidades avanzadas

## Objetivo
- Migrar datos de SQLite a SQL Server sin perdida de informacion
- Minimizar el tiempo de inactividad del sistema
- Verificar integridad de datos despues de la migracion
- Establecer un proceso reproducible para migraciones futuras

## Responsables
- Administrador de Base de Datos (DBA) - Principal
- Administrador del sistema - Secundario
- Equipo de desarrollo - Soporte

## Pre-requisitos

### 1. Infraestructura
- Servidor SQL Server instalado y configurado
- Conexion de red entre los servidores si es aplicable
- Espacio suficiente en disco para archivos temporales

### 2. Acceso
- Credenciales de administrador para SQL Server
- Credenciales para la base de datos SQLite
- Acceso a archivos de migracion y scripts

### 3. Preparacion
- Backup completo de la base de datos SQLite antes de iniciar
- Validar que la version de SQL Server sea compatible con el esquema
- Verificar conectividad entre sistemas

## Procedimiento de Migracion

### Fase 1: Preparacion (Antes de iniciar la migracion)

#### 1.1 Backup del Sistema
1. Realizar backup completo de la base de datos SQLite:
   ```
   backup_db.bat
   ```
2. Documentar el nombre y fecha del backup
3. Verificar integridad del backup
4. Detener todas las aplicaciones que accedan a la base de datos

#### 1.2 Verificacion del Entorno Destino
1. Confirmar que SQL Server esta disponible y accesible
2. Crear la base de datos destino en SQL Server con el esquema correcto
3. Validar permisos de escritura en la base de datos destino
4. Verificar conexion entre origen y destino

### Fase 2: Migracion de Estructura

#### 2.1 Crear Esquema en SQL Server
1. Ejecutar el script `schema.sql` para SQL Server en la base de datos destino
2. Verificar que todas las tablas se hayan creado correctamente
3. Confirmar que todos los indices, triggers y vistas se hayan creado

#### 2.2 Validacion del Esquema
1. Comparar estructura de tablas entre SQLite y SQL Server
2. Verificar que los tipos de datos sean compatibles
3. Confirmar que las restricciones se hayan aplicado correctamente

### Fase 3: Migracion de Datos

#### 3.1 Exportar Datos desde SQLite
1. Usar herramienta de exportacion para generar archivos CSV o SQL
2. Extraer datos de cada tabla por separado para manejo mas eficiente
3. Verificar que todos los archivos de exportacion se hayan creado correctamente

#### 3.2 Importar Datos a SQL Server
1. Cargar los archivos de datos extraidos a SQL Server
2. Utilizar herramientas como BULK INSERT o SSIS para carga eficiente
3. Verificar que todas las filas se hayan importado correctamente
4. Validar integridad referencial despues de la importacion

#### 3.3 Validacion de Datos
1. Comparar conteos de registros entre ambas bases de datos
2. Verificar que los datos criticos se hayan migrado correctamente
3. Confirmar que las relaciones entre tablas se mantengan intactas

### Fase 4: Pruebas Post-Migracion

#### 4.1 Pruebas de Integridad
1. Ejecutar verificaciones de consistencia en SQL Server
2. Validar que todas las vistas y procedimientos funcionen correctamente
3. Confirmar que los triggers se ejecuten como se espera

#### 4.2 Pruebas Funcionales
1. Conectar aplicacion al sistema SQL Server
2. Ejecutar pruebas basicas de todas las funcionalidades del sistema
3. Verificar que las operaciones CRUD funcionen correctamente
4. Probar reportes y consultas complejas

### Fase 5: Transicion al Nuevo Sistema

#### 5.1 Configuracion del Sistema
1. Actualizar archivos de configuracion para apuntar a SQL Server
2. Probar conexion del sistema antes de la activacion completa
3. Coordinar con usuarios la transicion al nuevo sistema

#### 5.2 Activacion del Sistema
1. Iniciar el sistema con conexion a SQL Server
2. Monitorear el sistema durante las primeras horas de operacion
3. Resolver problemas inmediatos si los hubiera

## Procedimiento de Rollback

### En Caso de Falla Critica
1. Detener inmediatamente el sistema en SQL Server
2. Restaurar base de datos SQLite desde el backup original:
   ```
   restore_db.bat backup\nombre_backup_original.db
   ```
3. Reiniciar sistema con base de datos SQLite
4. Documentar problema encontrado y reprogramar migracion si es necesario

### Requisitos para Rollback
- Mantener el backup original durante toda la migracion
- No sobrescribir la instalacion original hasta confirmar exito
- Tener procedimientos claros para revertir configuraciones

## Verificacion Final

### 1. Validacion Completa
- Confirmar que todos los datos se hayan migrado correctamente
- Verificar que todas las funcionalidades del sistema operen normalmente
- Asegurar que los tiempos de respuesta sean aceptables

### 2. Documentacion
- Registrar detalles de la migracion (fecha, hora, responsable)
- Anotar cualquier problema encontrado y como se resolvio
- Actualizar documentacion de configuracion del sistema

## Problemas Comunes y Soluciones

### 1. Incompatibilidad de tipos de datos
- **Sintoma**: Error durante importacion de datos
- **Solucion**: Mapear manualmente tipos de datos entre SQLite y SQL Server

### 2. Violaciones de integridad referencial
- **Sintoma**: Error al insertar datos debido a claves foraneas
- **Solucion**: Importar tablas en el orden correcto o deshabilitar temporalmente restricciones

### 3. Tiempo excesivo de migracion
- **Sintoma**: Proceso toma mas tiempo del planificado
- **Solucion**: Considerar migracion por partes o durante periodos de baja actividad

### 4. Perdida de datos
- **Sintoma**: Menos registros en destino que en origen
- **Solucion**: Verificar filtros aplicados durante exportacion/importacion

## Monitoreo Post-Migracion

### Primer Dia
- Monitorear continuamente el rendimiento del sistema
- Verificar que no se presenten errores inesperados
- Asegurar que los usuarios puedan acceder normalmente

### Primera Semana
- Revisar logs de aplicacion y base de datos
- Confirmar que todas las funcionalidades avanzadas operen correctamente
- Validar tiempos de respuesta del sistema

## Documentacion Relacionada
- Runbook de backup y restore
- Documentacion del modelo de datos
- Guia de configuracion del sistema para SQL Server
- Procedimientos de administracion de SQL Server