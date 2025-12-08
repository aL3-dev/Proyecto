@echo off
REM Script de mantenimiento para SQLite
REM sqlite_maintenance.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"

echo Ejecutando mantenimiento de base de datos SQLite...
echo.

echo Optimizando base de datos (VACUUM)...
sqlite3 "%DB_PATH%" "VACUUM;"

echo Reindexando base de datos...
sqlite3 "%DB_PATH%" "REINDEX;"

echo Verificando integridad de la base de datos...
sqlite3 "%DB_PATH%" "PRAGMA integrity_check;"

echo.
echo Mantenimiento completado.
pause