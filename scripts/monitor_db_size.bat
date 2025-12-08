@echo off
REM Script de monitoreo de tamano de base de datos
REM monitor_db_size.bat

REM Obtener la ruta absoluta del directorio actual
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"

echo Monitoreando tamano de la base de datos...
echo.

echo Informacion del archivo de base de datos:
dir "%DB_PATH%"

echo.
echo Tamano actual de la base de datos (en bytes):
for %%A in ("%DB_PATH%") do echo %%~zA

echo.
echo Tamano actual de la base de datos (en MB):
for %%A in ("%DB_PATH%") do set /A MB_SIZE=%%~zA/1024/1024
echo %MB_SIZE% MB

echo.
echo Monitoreo de tamano completado.
pause