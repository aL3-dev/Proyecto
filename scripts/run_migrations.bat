@echo off
REM Script para ejecutar migraciones de base de datos
REM run_migrations.bat

echo Ejecutando migraciones de base de datos...
echo.

set PYTHONPATH=%PYTHONPATH%;.
python -m scripts.migrator

if %ERRORLEVEL% EQU 0 (
    echo Migraciones ejecutadas correctamente.
) else (
    echo Error al ejecutar migraciones.
)

pause