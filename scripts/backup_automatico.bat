@echo off
REM Script de backup automatizado para SQLite
REM backup_automatico.bat

REM Configuracion
set "SCRIPT_DIR=%~dp0"
set "DB_PATH=%SCRIPT_DIR%..\database\taller.db"
set "BACKUP_DIR=%SCRIPT_DIR%..\backup"
set "LOG_FILE=%SCRIPT_DIR%..\operations\logs\backup_log.txt"

REM Crear directorio de backup si no existe
if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"

REM Generar timestamp para el archivo de backup
set TIMESTAMP=%date:~6,4%%date:~3,2%%date:~0,2%_%time:~0,2%%time:~3,2%%time:~6,2%
set TIMESTAMP=%TIMESTAMP: =0%
set "BACKUP_FILE=%BACKUP_DIR%\backup_taller_%TIMESTAMP%.db"

REM Asegurar que el directorio de logs exista
if not exist "%SCRIPT_DIR%..\operations\logs" mkdir "%SCRIPT_DIR%..\operations\logs"

REM Realizar backup
echo [%date% %time%] Iniciando backup: %BACKUP_FILE% >> "%LOG_FILE%"

if exist "%DB_PATH%" (
    copy "%DB_PATH%" "%BACKUP_FILE%"
    if %ERRORLEVEL% EQU 0 (
        echo [%date% %time%] Backup completado exitosamente: %BACKUP_FILE% >> "%LOG_FILE%"
        echo Backup completado exitosamente: %BACKUP_FILE%
        
        REM Mantener solo los últimos 10 backups
        echo [%date% %time%] Limpiando backups antiguos... >> "%LOG_FILE%"
        for /f "skip=10 tokens=*" %%i in ('dir /b /o:d "%BACKUP_DIR%\backup_taller_*.db"') do (
            del "%BACKUP_DIR%\%%i"
            echo [%date% %time%] Backup eliminado: %%i >> "%LOG_FILE%"
        )
    ) else (
        echo [%date% %time%] ERROR: Fallo al crear backup >> "%LOG_FILE%"
        echo ERROR: Fallo al crear backup
    )
) else (
    echo [%date% %time%] ERROR: Base de datos no encontrada en: %DB_PATH% >> "%LOG_FILE%"
    echo ERROR: Base de datos no encontrada en: %DB_PATH%
)

REM Verificar tamaño del backup
if exist "%BACKUP_FILE%" (
    for %%A in ("%BACKUP_FILE%") do (
        echo [%date% %time%] Tamaño del backup: %%~zA bytes >> "%LOG_FILE%"
    )
)

echo [%date% %time%] Backup automatico completado >> "%LOG_FILE%"