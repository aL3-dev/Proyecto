@echo off
REM Script de restore para SQLite
REM restore_db.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set BACKUP_FILE=%1

if "%BACKUP_FILE%"=="" (
    echo Uso: restore_db.bat ^<archivo_backup^>
    echo Ejemplo: restore_db.bat %%BACKUP_DIR%%\backup_taller_20250901_120000.db
    pause
    exit /b 1
)

REM Verificar si el archivo de backup existe
if not exist "%BACKUP_FILE%" (
    echo Error: El archivo de backup no existe: %BACKUP_FILE%
    pause
    exit /b 1
)

REM Hacer backup del estado actual antes de restaurar
set TIMESTAMP=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%%time:~6,2%
set TIMESTAMP=%TIMESTAMP: =0%
set "CURRENT_BACKUP=%BACKUP_DIR%\pre_restore_backup_%TIMESTAMP%.db"
if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"
copy "%DB_PATH%" "%CURRENT_BACKUP%"
echo Backup actual guardado como: %CURRENT_BACKUP%

REM Restaurar desde el archivo de backup
copy "%BACKUP_FILE%" "%DB_PATH%"

echo Restauracion completada desde: %BACKUP_FILE%
pause