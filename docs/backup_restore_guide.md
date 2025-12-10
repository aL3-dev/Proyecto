# Guía para Backups y Restore Automatizados

## Configuración de Backups Automatizados

### 1. Usando el Programador de Tareas de Windows

#### Opción A: Interfaz Gráfica
1. Abrir "Panel de Control" → "Herramientas Administrativas" → "Programador de Tareas"
2. Hacer clic en "Crear Tarea Básica..."
3. Dar un nombre (ej. "BackupAutomáticoTaller")
4. Configurar el desencadenador:
   - Diario: para backups diarios
   - Semanal: para backups semanales
   - Mensual: para backups mensuales
5. Configurar la acción: "Iniciar un programa"
6. Programa: `C:\Users\aleja\Desktop\Proyecto\scripts\backup_automatico.bat`

#### Opción B: Línea de comandos
Para crear una tarea de backup diario a las 2:00 AM:
```
schtasks /create /tn "BackupTallerDiario" /tr "C:\Users\aleja\Desktop\Proyecto\scripts\backup_automatico.bat" /sc daily /st 02:00:00
```

Para crear una tarea de backup semanal (domingo a las 3:00 AM):
```
schtasks /create /tn "BackupTallerSemanal" /tr "C:\Users\aleja\Desktop\Proyecto\scripts\backup_automatico.bat" /sc weekly /d SUN /st 03:00:00
```

Para eliminar una tarea programada:
```
schtasks /delete /tn "NombreTarea" /f
```

### 2. Scripts Disponibles

#### backup_automatico.bat
- Crea backups con timestamp
- Mantiene solo los últimos 10 backups
- Verifica la integridad del backup
- Registra actividades en log

#### restore_automatico.bat
- Restaura desde un archivo específico
- Verifica la integridad antes y después de la restauración
- Crea un backup de seguridad antes de restaurar

#### verify_backups.bat
- Verifica la integridad de todos los backups
- Registra cuántos son válidos y cuántos están corruptos
- Envia alertas si hay problemas

#### emergency_restore.bat
- Restaura desde el backup más reciente
- Ideal para situaciones de emergencia
- Pide confirmación antes de sobrescribir la base de datos

#### schedule_backups.bat
- Proporciona instrucciones para configurar backups programados

## Configuración Recomendada

### Frecuencia de Backups
- **Producción (alta carga):** Diario a las 2:00 AM
- **Desarrollo/Pruebas:** Semanal (domingo a las 3:00 AM)
- **Crítico:** Diario + Horario (cada 4 horas)

### Política de Retención
- **Backups diarios:** Últimos 30 días
- **Backups semanales:** Últimos 6 meses  
- **Backups mensuales:** Últimos 2 años

## Scripts de Ejemplo para Políticas Avanzadas

### backup_retention_policy.bat (conceptual)
```
# Este script mantendría:
- Últimos 7 backups diarios
- Últimos 4 backups semanales
- Últimos 12 backups mensuales
```

## Monitoreo y Alertas

Los scripts crean logs en:
`C:\Users\aleja\Desktop\Proyecto\operations\logs\`

Archivos de log generados:
- backup_log.txt
- restore_log.txt
- verify_backup_log.txt
- emergency_restore_log.txt

## Pruebas Recomendadas

1. Probar el backup diario manualmente antes de automatizarlo
2. Probar la restauración desde un backup
3. Verificar la integridad de los backups periódicamente
4. Probar el restore de emergencia

## Consideraciones de Seguridad

- Asegurar permisos adecuados para los directorios
- Cifrar backups si contienen datos sensibles
- Almacenar backups en ubicaciones físicamente separadas
- Monitorear accesos no autorizados a los archivos de backup