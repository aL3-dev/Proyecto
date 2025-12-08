@echo off
REM Script de optimizacion de base de datos SQLite
REM optimize_db.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"

echo Optimizando base de datos SQLite...
echo.

echo Ejecutando VACUUM...
sqlite3 "%DB_PATH%" "VACUUM;"

echo Ejecutando REINDEX...
sqlite3 "%DB_PATH%" "REINDEX;"

echo Actualizando estadisticas de ANALYZE (no aplica en SQLite pero se mantiene para compatibilidad conceptual)...
echo Nota: SQLite no tiene ANALYZE como PostgreSQL, pero VACUUM y REINDEX realizan funciones similares.

echo.
echo Optimizacion completada.
pause