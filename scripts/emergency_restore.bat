@echo off
REM Script para restauración de emergencia
REM emergency_restore.bat

REM Configuracion
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set "LOG_FILE=%SCRIPT_DIR%..\operations\logs\emergency_restore_log.txt"

REM Asegurar que el directorio de logs exista
if not exist "%SCRIPT_DIR%..\operations\logs" mkdir "%SCRIPT_DIR%..\operations\logs"

echo [%date% %time%] Iniciando restauracion de emergencia >> "%LOG_FILE%"

REM Mostrar backups disponibles
echo.
echo Backups disponibles:
dir /b /o:d "%BACKUP_DIR%\backup_taller_*.db"

REM Obtener el backup mas reciente
for /f "tokens=*" %%i in ('dir /b /o:d "%BACKUP_DIR%\backup_taller_*.db"') do (
    set LATEST_BACKUP=%%i
)

if defined LATEST_BACKUP (
    echo.
    echo Backup mas reciente encontrado: %LATEST_BACKUP%
    echo.
    echo ADVERTENCIA: Esto sobrescribirá la base de datos actual
    set /p CONFIRM=¿Desea continuar con la restauración? (s/n): 
    
    if /i "%CONFIRM%"=="s" (
        set BACKUP_FILE=%BACKUP_DIR%\%LATEST_BACKUP%
        
        REM Verificar integridad del backup
        echo [%date% %time%] Verificando integridad del backup: %BACKUP_FILE% >> "%LOG_FILE%"
        sqlite3 "%BACKUP_FILE%" "PRAGMA integrity_check;" > "%TEMP%\integrity_check.txt"
        set /p INTEGRITY_RESULT=<"%TEMP%\integrity_check.txt"
        del "%TEMP%\integrity_check.txt"
        
        if "%INTEGRITY_RESULT%"=="ok" (
            REM Hacer backup de seguridad antes de restaurar
            set TIMESTAMP=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%%time:~6,2%
            set TIMESTAMP=%TIMESTAMP: =0%
            set "CURRENT_BACKUP=%BACKUP_DIR%\emergency_backup_%TIMESTAMP%.db"
            
            if exist "%DB_PATH%" (
                copy "%DB_PATH%" "%CURRENT_BACKUP%"
                echo [%date% %time%] Backup de seguridad creado: %CURRENT_BACKUP% >> "%LOG_FILE%"
            )
            
            REM Realizar la restauración
            copy "%BACKUP_FILE%" "%DB_PATH%"
            
            REM Verificar integridad después de la restauración
            sqlite3 "%DB_PATH%" "PRAGMA integrity_check;" > "%TEMP%\integrity_after.txt"
            set /p INTEGRITY_AFTER=<"%TEMP%\integrity_after.txt"
            del "%TEMP%\integrity_after.txt"
            
            if "%INTEGRITY_AFTER%"=="ok" (
                echo [%date% %time%] Restauracion de emergencia completada exitosamente >> "%LOG_FILE%"
                echo Restauracion de emergencia completada exitosamente
                echo Base de datos restaurada desde: %LATEST_BACKUP%
            ) else (
                echo [%date% %time%] ERROR: Problemas despues de la restauracion >> "%LOG_FILE%"
                echo ERROR: Problemas despues de la restauracion
                pause
                exit /b 1
            )
        ) else (
            echo [%date% %time%] ERROR: Backup corrupto, no se puede restaurar >> "%LOG_FILE%"
            echo ERROR: Backup corrupto, no se puede restaurar
            pause
            exit /b 1
        )
    ) else (
        echo [%date% %time%] Restauracion cancelada por el usuario >> "%LOG_FILE%"
        echo Restauracion cancelada
    )
) else (
    echo [%date% %time%] ERROR: No se encontraron backups disponibles >> "%LOG_FILE%"
    echo ERROR: No se encontraron backups disponibles
    pause
    exit /b 1
)

echo [%date% %time%] Restauracion de emergencia completada >> "%LOG_FILE%"