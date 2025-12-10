@echo off
REM Script de verificación diaria para incluir en tareas programadas
REM daily_check.bat

REM Configuracion
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set "LOG_FILE=%SCRIPT_DIR%..\operations\logs\daily_check.txt"

REM Asegurar que el directorio de logs exista
if not exist "%SCRIPT_DIR%..\operations\logs" mkdir "%SCRIPT_DIR%..\operations\logs"

echo [%date% %time%] Iniciando verificacion diaria >> "%LOG_FILE%"

REM 1. Verificar integridad de la base de datos actual
echo [%date% %time%] Verificando integridad de la base de datos >> "%LOG_FILE%"
for /f "tokens=*" %%i in ('sqlite3 "%DB_PATH%" "PRAGMA integrity_check;"') do (
    set INTEGRITY_RESULT=%%i
)
if "%INTEGRITY_RESULT%"=="ok" (
    echo [%date% %time%] Base de datos OK: %INTEGRITY_RESULT% >> "%LOG_FILE%"
) else (
    echo [%date% %time%] ERROR en base de datos: %INTEGRITY_RESULT% >> "%LOG_FILE%"
    echo ERROR: %INTEGRITY_RESULT%
)

REM 2. Verificar espacio disponible
for %%A in ("%DB_PATH%") do (
    set DB_SIZE=%%~zA
)
echo [%date% %time%] Tamaño de base de datos: %DB_SIZE% bytes >> "%LOG_FILE%"

REM 3. Verificar cantidad de backups
set BACKUP_COUNT=0
for %%f in ("%BACKUP_DIR%\*.db") do (
    set /a BACKUP_COUNT+=1
)
echo [%date% %time%] Cantidad de backups: %BACKUP_COUNT >> "%LOG_FILE%"

REM 4. Verificar el backup mas reciente
for /f "tokens=*" %%i in ('dir /b /o:d "%BACKUP_DIR%\*.db" 2^>nul') do (
    set LATEST_BACKUP=%%i
)
if defined LATEST_BACKUP (
    echo [%date% %time%] Backup mas reciente: %LATEST_BACKUP% >> "%LOG_FILE%"
) else (
    echo [%date% %time%] No se encontraron backups >> "%LOG_FILE%"
    REM Forzar backup si no hay backups
    call "%SCRIPT_DIR%backup_automatico.bat"
)

REM 5. Si es domingo, hacer backup semanal adicional
for /f "tokens=1" %%a in ('date /t') do (
    set DAY_OF_WEEK=%%a
)
if /i "%DAY_OF_WEEK%"=="domingo" (
    echo [%date% %time%] Dia de backup semanal >> "%LOG_FILE%"
    call "%SCRIPT_DIR%backup_automatico.bat"
)

REM 6. Limpiar logs antiguos (mayores a 30 dias)
echo [%date% %time%] Limpiando logs antiguos... >> "%LOG_FILE%"
forfiles /p "%SCRIPT_DIR%..\operations\logs" /m "*.txt" /d -30 /c "cmd /c del @path"

echo [%date% %time%] Verificacion diaria completada >> "%LOG_FILE%"