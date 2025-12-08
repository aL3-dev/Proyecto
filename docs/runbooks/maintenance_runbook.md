# Runbook: Mantenimiento de Base de Datos

## Descripcion
Este runbook describe los procedimientos de mantenimiento preventivo para la base de datos del sistema de gestion de taller mecanico.

## Frecuencia
- Diario: Verificacion basica de salud del sistema
- Semanal: Optimizacion completa y verificacion de integridad
- Mensual: Revision detallada de indices y estadisticas
- Anual: Revision completa del sistema y actualizacion de componentes

## Objetivo
- Mantener el rendimiento optimo del sistema
- Prevenir problemas de integridad de datos
- Garantizar la disponibilidad del sistema
- Extender la vida util del sistema de base de datos

## Responsables
- Administrador de Base de Datos (DBA)
- Administrador del sistema

## Procedimientos Diarios

### 1. Verificacion de Salud Basica
1. Ejecutar el script de verificacion de salud:
   ```
   health_check.bat
   ```
2. Verificar que todos los componentes principales esten funcionando
3. Revisar los logs del sistema para detectar errores
4. Confirmar que los backups automaticos se hayan realizado correctamente

### 2. Revision de Logs
1. Revisar el archivo de logs del sistema en `operations/logs/`
2. Buscar errores o advertencias relacionadas con la base de datos
3. Documentar cualquier anomalia detectada

## Procedimientos Semanales

### 1. Optimizacion Completa
1. Programar la ejecucion durante horas de baja actividad
2. Ejecutar el script de optimizacion:
   ```
   optimize_db.bat
   ```
3. Verificar que la operacion se haya completado exitosamente
4. Revisar el tamano de la base de datos despues de la optimizacion

### 2. Verificacion de Integridad
1. Ejecutar el script de verificacion de integridad:
   ```
   integrity_check.bat
   ```
2. Verificar que no haya errores de integridad reportados
3. Si se encuentran errores, seguir el procedimiento de recuperacion

### 3. Limpieza de Registros Antiguos
1. Ejecutar el script de limpieza:
   ```
   cleanup_logs.bat
   ```
2. Verificar que solo se hayan eliminado los registros fuera del periodo de retencion

## Procedimientos Mensuales

### 1. Analisis de Indices
1. Revisar el uso de indices en tablas con alto volumen de consultas
2. Ejecutar comandos de analisis para identificar indices faltantes o redundantes
3. Reindexar tablas grandes si es necesario
   ```
   sqlite3 taller.db "REINDEX;"
   ```

### 2. Revision de Diseno de Tablas
1. Verificar si hay tablas con alto porcentaje de espacio desperdiciado
2. Confirmar que los tipos de datos sigan siendo apropiados para los requerimientos actuales
3. Evaluar si es necesario reestructurar alguna tabla

### 3. Validacion de Backups
1. Probar restauracion desde backups semanales y mensuales
2. Verificar integridad de los archivos de backup
3. Confirmar que los datos se hayan restaurado correctamente

## Procedimientos Anuales

### 1. Actualizacion de Componentes
1. Verificar versiones actuales de SQLite
2. Planificar actualizaciones si existen versiones mas recientes estables
3. Realizar pruebas de compatibilidad en ambiente de pruebas

### 2. Revision del Diseño del Sistema
1. Revisar el modelo de datos para asegurar que sigue cumpliendo los requerimientos actuales
2. Evaluar la necesidad de normalizacion adicional o desnormalizacion para rendimiento
3. Revisar politicas de seguridad y acceso

## Herramientas de Mantenimiento

### Scripts Disponibles
- `health_check.bat`: Verificacion general del sistema
- `integrity_check.bat`: Verificacion de integridad de la base de datos
- `optimize_db.bat`: Optimizacion de la base de datos
- `monitor_db_size.bat`: Monitoreo del tamano de la base de datos
- `cleanup_logs.bat`: Limpieza de registros antiguos

### Programacion de Tareas
Para automatizar los procedimientos diarios y semanales, se recomienda usar el planificador de tareas de Windows:

- Diario: health_check.bat a las 6:00 AM
- Semanal: optimize_db.bat y integrity_check.bat cada domingo a las 2:00 AM
- Mensual: cleanup_logs.bat el primer dia de cada mes a las 3:00 AM

## Indicadores Clave de Rendimiento (KPIs)

### Rendimiento
- Tiempo de respuesta promedio de consultas: < 500ms
- Tiempo de respuesta maximo de consultas criticas: < 2000ms
- Porcentaje de tiempo de actividad: > 99%

### Integridad
- Resultados de PRAGMA integrity_check: "ok"
- Cantidad de errores de integridad: 0
- Porcentaje de archivos de backup validos: 100%

### Mantenimiento
- Frecuencia de ejecucion de tareas de mantenimiento: 100% segun programacion
- Tiempo promedio de restauracion desde backup: < 30 minutos

## Problemas Comunes y Soluciones

### 1. Alto uso de disco
- **Sintoma**: El disco donde reside la base de datos esta casi lleno
- **Solucion**: 
  1. Ejecutar `optimize_db.bat` para liberar espacio no utilizado
  2. Revisar politica de retencion de backups
  3. Considerar archivado de datos historicos

### 2. Rendimiento lento
- **Sintoma**: Consultas que normalmente son rapidas se vuelven lentas
- **Solucion**:
  1. Verificar uso de indices apropiados
  2. Ejecutar `optimize_db.bat`
  3. Revisar consultas lentas en logs

### 3. Corrupcion de base de datos
- **Sintoma**: Error al acceder a la base de datos o resultados inesperados
- **Solucion**:
  1. Ejecutar `integrity_check.bat` para verificar el grado de corrupcion
  2. Restaurar desde el backup mas reciente
  3. Documentar el incidente y posibles causas

## Documentacion de Mantenimiento
- Registrar todas las actividades de mantenimiento en `operations/logs/maintenance.log`
- Notificar al equipo de gestion sobre cualquier cambio importante
- Actualizar este runbook segun sea necesario

## Documentacion Relacionada
- Runbook de backup y restore
- Politicas de seguridad de datos
- Procedimientos de recuperacion ante desastres