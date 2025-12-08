@echo off
REM Script de backup para SQLite
REM backup_db.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"

REM Crear directorio de backup si no existe
if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"

REM Generar timestamp para el archivo de backup
set TIMESTAMP=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%%time:~6,2%
set TIMESTAMP=%TIMESTAMP: =0%
set "BACKUP_FILE=%BACKUP_DIR%\backup_taller_%TIMESTAMP%.db"

REM Realizar backup
copy "%DB_PATH%" "%BACKUP_FILE%"

echo Backup completado: %BACKUP_FILE%
pause