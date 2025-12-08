@echo off
REM Script para limpiar registros temporales o antiguos
REM cleanup_logs.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set DAYS_TO_KEEP=30

echo Limpiando registros antiguos...
echo.

echo Eliminando registros de auditoria anteriores a %DAYS_TO_KEEP% dias...
sqlite3 "%DB_PATH%" "DELETE FROM auditoria WHERE fecha_hora < datetime('now', '-%DAYS_TO_KEEP% days');"

echo Eliminando registros de la tabla de registros anteriores a %DAYS_TO_KEEP% dias...
sqlite3 "%DB_PATH%" "DELETE FROM registros WHERE fecha_hora < datetime('now', '-%DAYS_TO_KEEP% days');"

echo.
echo Limpieza de registros antiguos completada.
echo Se mantuvieron registros de los ultimos %DAYS_TO_KEEP% dias.

pause