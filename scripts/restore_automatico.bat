@echo off
REM Script de restore automatizado con validación para SQLite
REM restore_automatico.bat

REM Configuracion
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set "LOG_FILE=%SCRIPT_DIR%..\operations\logs\restore_log.txt"
set "BACKUP_FILE=%1"

REM Asegurar que el directorio de logs exista
if not exist "%SCRIPT_DIR%..\operations\logs" mkdir "%SCRIPT_DIR%..\operations\logs"

REM Verificar si se proporcionó un archivo de backup
if "%BACKUP_FILE%"=="" (
    echo [%date% %time%] ERROR: No se proporcionó archivo de backup >> "%LOG_FILE%"
    echo Uso: restore_automatico.bat ^<archivo_backup^>
    echo Ejemplo: restore_automatico.bat %%BACKUP_DIR%%\backup_taller_20250901_120000.db
    pause
    exit /b 1
)

REM Verificar si el archivo de backup existe
if not exist "%BACKUP_FILE%" (
    echo [%date% %time%] ERROR: El archivo de backup no existe: %BACKUP_FILE% >> "%LOG_FILE%"
    echo Error: El archivo de backup no existe: %BACKUP_FILE%
    pause
    exit /b 1
)

REM Verificar integridad del backup antes de restaurar
echo [%date% %time%] Verificando integridad del backup... >> "%LOG_FILE%"
sqlite3 "%BACKUP_FILE%" "PRAGMA integrity_check;" > "%TEMP%\integrity_check.txt"
set /p INTEGRITY_RESULT=<"%TEMP%\integrity_check.txt"
del "%TEMP%\integrity_check.txt"

if not "%INTEGRITY_RESULT%"=="ok" (
    echo [%date% %time%] ERROR: Backup corrupto o con problemas de integridad: %INTEGRITY_RESULT% >> "%LOG_FILE%"
    echo Error: Backup corrupto o con problemas de integridad
    echo Resultado: %INTEGRITY_RESULT%
    pause
    exit /b 1
)

REM Hacer backup del estado actual antes de restaurar
set TIMESTAMP=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%%time:~6,2%
set TIMESTAMP=%TIMESTAMP: =0%
set "CURRENT_BACKUP=%BACKUP_DIR%\pre_restore_backup_%TIMESTAMP%.db"

if exist "%DB_PATH%" (
    copy "%DB_PATH%" "%CURRENT_BACKUP%"
    echo [%date% %time%] Backup actual guardado como: %CURRENT_BACKUP% >> "%LOG_FILE%"
)

REM Restaurar desde el archivo de backup
copy "%BACKUP_FILE%" "%DB_PATH%"

REM Verificar integridad después de la restauración
sqlite3 "%DB_PATH%" "PRAGMA integrity_check;" > "%TEMP%\integrity_check_after.txt"
set /p INTEGRITY_AFTER=<"%TEMP%\integrity_check_after.txt"
del "%TEMP%\integrity_check_after.txt"

if "%INTEGRITY_AFTER%"=="ok" (
    echo [%date% %time%] Restauracion completada exitosamente desde: %BACKUP_FILE% >> "%LOG_FILE%"
    echo [%date% %time%] Integridad verificada: %INTEGRITY_AFTER% >> "%LOG_FILE%"
    echo Restauracion completada exitosamente desde: %BACKUP_FILE%
    echo Integridad verificada: %INTEGRITY_AFTER%
) else (
    echo [%date% %time%] ERROR: Problemas de integridad despues de la restauracion: %INTEGRITY_AFTER% >> "%LOG_FILE%"
    echo ERROR: Problemas de integridad despues de la restauracion
    echo Resultado: %INTEGRITY_AFTER%
    pause
    exit /b 1
)

echo [%date% %time%] Restore automatico completado >> "%LOG_FILE%"