# Runbook: Restauracion de Base de Datos

## Descripcion
Este runbook describe el procedimiento para restaurar la base de datos del sistema de gestion de taller mecanico desde un backup.

## Frecuencia
- Restauracion bajo demanda: Cuando se detecta corrupcion de datos, perdida de informacion o fallo critico del sistema
- Restauracion de prueba: Periodicamente para verificar la integridad de los backups

## Objetivo
- Recuperar la funcionalidad del sistema despues de un fallo
- Restaurar los datos perdidos o corrompidos
- Minimizar el tiempo de inactividad del sistema

## Responsables
- Administrador de Base de Datos (DBA) - Principal
- Administrador del sistema - Secundario

## Precauciones Importantes
> ⚠️ ADVERTENCIA: La restauracion de una base de datos sobrescribe los datos actuales. 
> Siempre hacer un backup antes de proceder con la restauracion.

## Procedimiento de Restauracion

### 1. Preparacion
1. Identificar la causa del problema que requiere restauracion
2. Evaluar cual backup es el mas apropiado para restaurar
3. Hacer un backup de la base de datos actual como precaucion:
   ```
   backup_db.bat
   ```
4. Coordinar con el equipo de trabajo la interrupcion del sistema
5. Asegurarse de que no haya conexiones activas a la base de datos
6. Detener todas las aplicaciones que accedan a la base de datos

### 2. Ejecucion de la Restauracion
1. Abrir una consola de comandos como administrador
2. Navegar al directorio del proyecto
3. Ejecutar el comando con el archivo de backup especifico:
   ```
   restore_db.bat backup\nombre_del_archivo_backup.db
   ```
   Ejemplo:
   ```
   restore_db.bat backup\backup_taller_20250901_120000.db
   ```

### 3. Verificacion Post-Restauracion
1. Iniciar la aplicacion del sistema
2. Realizar pruebas basicas de conexion a la base de datos
3. Verificar que los datos principales esten disponibles (clientes, vehiculos, etc.)
4. Probar funcionalidades criticas del sistema
5. Confirmar que todos los usuarios puedan acceder al sistema

## Procedimiento de Restauracion de Prueba

### 1. Restauracion en Ambiente de Prueba
1. Copiar el archivo de backup a un ambiente de pruebas aislado
2. Realizar la restauracion en este ambiente
3. Ejecutar pruebas completas para verificar integridad de datos
4. Documentar cualquier problema encontrado

## Problemas Comunes y Soluciones

### 1. Error de permisos de archivo
- **Sintoma**: No se puede escribir en el archivo de base de datos
- **Solucion**: Verificar permisos de escritura y cerrar cualquier aplicacion que este usando la base de datos

### 2. Backup corrupto o incompleto
- **Sintoma**: Error durante la restauracion o base de datos no funcional despues
- **Solucion**: Probar con otro archivo de backup disponible

### 3. Error de version de base de datos
- **Sintoma**: La base de datos no se abre o hay incompatibilidades
- **Solucion**: Verificar que el backup corresponda a la misma version de SQLite

### 4. Espacio en disco insuficiente
- **Sintoma**: Error durante la copia del archivo de backup
- **Solucion**: Verificar espacio disponible y liberar espacio si es necesario

## Validacion de Integridad
1. Ejecutar comandos de verificacion de integridad:
   ```
   sqlite3 taller.db "PRAGMA integrity_check;"
   ```
2. Verificar que todas las tablas principales contengan datos
3. Confirmar que las relaciones entre tablas se mantengan intactas

## Reporte Post-Restauracion
- Documentar la fecha y hora de la restauracion
- Registrar el motivo de la restauracion
- Anotar el backup utilizado
- Listar cualquier problema encontrado durante el proceso
- Notificar al equipo de gestion cuando el sistema este operativo

## Documentacion Relacionada
- Runbook de backup de base de datos
- Log de operaciones del sistema
- Politicas de recuperacion ante desastres