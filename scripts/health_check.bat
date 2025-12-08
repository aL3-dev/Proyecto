@echo off
REM Script de verificacion de salud del sistema de base de datos
REM health_check.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"

echo Ejecutando verificacion de salud del sistema de base de datos...
echo.

echo 1. Verificando existencia del archivo de base de datos...
if exist "%DB_PATH%" (
    echo    OK - Base de datos encontrada
) else (
    echo    ERROR - Base de datos no encontrada en: %DB_PATH%
)

echo.
echo 2. Verificando integridad de la base de datos...
for /f "tokens=*" %%i in ('sqlite3 "%DB_PATH%" "PRAGMA integrity_check;"') do (
    set INTEGRITY_RESULT=%%i
)
if "%INTEGRITY_RESULT%"=="ok" (
    echo    OK - Base de datos sin errores de integridad
) else (
    echo    ERROR - Problemas de integridad encontrados: %INTEGRITY_RESULT%
)

echo.
echo 3. Contando registros en tablas principales...
echo    Clientes: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM clientes;"
echo    Vehiculos: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM vehiculos;"
echo    Empleados: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM empleados;"
echo    Servicios: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM servicios;"
echo    Repuestos: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM repuestos;"
echo    Cotizaciones: && sqlite3 "%DB_PATH%" "SELECT COUNT(*) FROM cotizaciones;"

echo.
echo 4. Verificando ultima fecha de backup...
if exist "%BACKUP_DIR%\" (
    echo    Directorio de backup encontrado
    dir /b /o:d "%BACKUP_DIR%\*.db" 2>nul > nul
    if errorlevel 1 (
        echo    No se encontraron backups recientes
    ) else (
        for /f "tokens=*" %%i in ('dir /b /o:d "%BACKUP_DIR%\*.db" 2^>nul') do (
            set LAST_BACKUP=%%i
        )
        echo    Ultimo backup: !LAST_BACKUP!
    )
) else (
    echo    ERROR - Directorio de backup no encontrado
)

echo.
echo Verificacion de salud completada.
pause