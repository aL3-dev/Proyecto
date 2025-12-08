# Runbook: Backup de Base de Datos

## Descripcion
Este runbook describe el procedimiento para realizar backup de la base de datos del sistema de gestion de taller mecanico.

## Frecuencia
- Backup diario automatico: Programado para ejecutarse diariamente a las 2:00 AM
- Backup semanal completo: Cada domingo despues de horas de trabajo
- Backup antes de actualizaciones: Siempre antes de aplicar actualizaciones al sistema

## Objetivo
- Preservar la integridad de los datos del sistema
- Permitir la restauracion rapida en caso de fallos
- Cumplir con los requisitos de continuidad del negocio

## Responsables
- Administrador de Base de Datos (DBA)
- Administrador del sistema (respaldo)

## Procedimiento Automatico

### 1. Backup Diario
- El script `backup_db.bat` se ejecuta automaticamente
- Utiliza el siguiente comando:
  ```
  backup_db.bat
  ```
- El backup se guarda en el directorio `backup/`
- El nombre del archivo sigue el formato: `backup_taller_YYYYMMDD_HHMMSS.db`

### 2. Verificacion del Proceso
- Confirmar que el archivo de backup se creo correctamente
- Verificar que el tamano del archivo no sea 0 bytes
- Validar que la fecha y hora del archivo sean correctas

## Procedimiento Manual

### 1. Ejecutar Backup Manual
1. Abrir una consola de comandos como administrador
2. Navegar al directorio del proyecto
3. Ejecutar el comando:
   ```
   backup_db.bat
   ```
4. Esperar a que se complete el proceso
5. Confirmar que se muestra el mensaje "Backup completado"

### 2. Verificacion Manual
1. Ir al directorio `backup/`
2. Verificar que el archivo con la fecha y hora actual exista
3. Confirmar que el tamano del archivo es razonable (similar a la base de datos original)

## Consideraciones de Seguridad
- Los archivos de backup deben almacenarse en una ubicacion segura
- Considerar la encriptacion para backups que se almacenen externamente
- Mantener unicamente los backups necesarios para cumplir con politicas de retencion

## Retencion de Backups
- Mantener backups diarios por 7 dias
- Mantener backups semanales por 4 semanas
- Mantener backups mensuales por 12 meses

## Verificacion de Restauracion
- Probar periodicamente la restauracion desde backups
- Verificar la integridad de los datos restaurados
- Documentar cualquier problema encontrado

## Problemas Comunes y Soluciones

### 1. Espacio en disco insuficiente
- **Sintoma**: El proceso de backup falla o no se completa
- **Solucion**: Verificar espacio disponible y eliminar backups antiguos si es necesario

### 2. Archivo de backup con tamano 0 bytes
- **Sintoma**: El archivo de backup existe pero tiene tamano 0
- **Solucion**: Verificar que la base de datos no este bloqueada por otra aplicacion

### 3. Fallo en la creacion del directorio de backup
- **Sintoma**: Error indicando que no se puede crear el directorio backup/
- **Solucion**: Verificar permisos de escritura en el directorio del proyecto

## Monitoreo
- Verificar diariamente que los backups se hayan creado correctamente
- Establecer alertas si un backup no se completa exitosamente
- Registrar en log cualquier anomalia detectada

## Documentacion Relacionada
- Runbook de restauracion de base de datos
- Politicas de seguridad de datos
- Procedimientos de recuperacion ante desastres