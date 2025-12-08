@echo off
REM Script de verificacion de integridad de base de datos SQLite
REM integrity_check.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"

echo Verificando integridad de la base de datos...
echo.

echo Ejecutando PRAGMA integrity_check...
sqlite3 "%DB_PATH%" "PRAGMA integrity_check;"

echo.
echo Verificacion de integridad completada.
pause