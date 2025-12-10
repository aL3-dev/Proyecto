@echo off
REM Script para verificar la integridad de los backups
REM verify_backups.bat

REM Configuracion
set "SCRIPT_DIR=%~dp0"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set "LOG_FILE=%SCRIPT_DIR%..\operations\logs\verify_backup_log.txt"

REM Asegurar que el directorio de logs exista
if not exist "%SCRIPT_DIR%..\operations\logs" mkdir "%SCRIPT_DIR%..\operations\logs"

echo [%date% %time%] Iniciando verificacion de backups... >> "%LOG_FILE%"

if not exist "%BACKUP_DIR%" (
    echo [%date% %time%] ERROR: Directorio de backup no encontrado >> "%LOG_FILE%"
    echo Directorio de backup no encontrado
    pause
    exit /b 1
)

REM Contar archivos de backup
set COUNT=0
for %%f in ("%BACKUP_DIR%\backup_taller_*.db") do (
    set /a COUNT+=1
)

echo [%date% %time%] Encontrados %COUNT% archivos de backup >> "%LOG_FILE%"
echo Encontrados %COUNT% archivos de backup

REM Verificar integridad de cada backup
set SUCCESS_COUNT=0
for %%f in ("%BACKUP_DIR%\backup_taller_*.db") do (
    echo Verificando %%f...
    sqlite3 "%%f" "PRAGMA integrity_check;" > "%TEMP%\verify_result.txt"
    set /p RESULT=<"%TEMP%\verify_result.txt"
    del "%TEMP%\verify_result.txt"
    
    if "%RESULT%"=="ok" (
        set /a SUCCESS_COUNT+=1
        echo [%date% %time%] Backup OK: %%f >> "%LOG_FILE%"
    ) else (
        echo [%date% %time%] ERROR en backup: %%f (%RESULT%) >> "%LOG_FILE%"
        echo ERROR en backup: %%f (%RESULT%)
    )
)

echo [%date% %time%] Verificacion completada: %SUCCESS_COUNT% de %COUNT% backups validos >> "%LOG_FILE%"
echo Verificacion completada: %SUCCESS_COUNT% de %COUNT% backups validos

REM Enviar alerta si hay problemas
if %SUCCESS_COUNT% NEQ %COUNT% (
    echo [%date% %time%] ALERTA: Algunos backups estan corruptos >> "%LOG_FILE%"
    echo ALERTA: %COUNT% - %SUCCESS_COUNT% backups estan corruptos
)

echo [%date% %time%] Verificacion de backups automaticos completada >> "%LOG_FILE%"