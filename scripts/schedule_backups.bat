@echo off
REM Script para programar backups automatizados
REM schedule_backups.bat

echo Configurando backups automatizados...
echo.

REM Mostrar instrucciones
echo 1. Abrir el panel de control de Windows
echo 2. Ir a "Herramientas administrativas" -> "Programador de tareas"
echo 3. Crear una tarea básica para programar el backup:
echo.
echo    Para backups diarios:
echo    - Disparador: Diariamente a la hora deseada (ej. 2:00 AM)
echo    - Acción: Iniciar un programa
echo    - Programa: %~dp0backup_automatico.bat
echo.
echo    Para backups semanales:
echo    - Disparador: Semanalmente (domingo) a la hora deseada
echo    - Acción: Iniciar un programa
echo    - Programa: %~dp0backup_automatico.bat
echo.
echo    Para backups mensuales:
echo    - Disparador: Mensualmente (primer dia del mes)
echo    - Acción: Iniciar un programa
echo    - Programa: %~dp0backup_automatico.bat
echo.
echo 4. Opcionalmente, puedes usar el comando schtasks para crear la tarea:
echo.
echo    Para backup diario a las 2 AM:
echo    schtasks /create /tn "BackupTallerDB" /tr "C:\Users\aleja\Desktop\Proyecto\scripts\backup_automatico.bat" /sc daily /st 02:00
echo.
echo    Para eliminar la tarea:
echo    schtasks /delete /tn "BackupTallerDB" /f
echo.
echo.
echo Instrucciones adicionales:
echo - Asegurate que el directorio C:\Users\aleja\Desktop\Proyecto exista
echo - El programa necesita tener permisos administrativos para algunas operaciones
echo - Se recomienda crear backups diarios fuera del horario de operación

pause