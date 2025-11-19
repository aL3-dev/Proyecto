# utils/logs.py
import logging
import os
from datetime import datetime
from config.settings import BASE_DIR

def configurar_logs():
    """Configurar el sistema de logging"""
    log_dir = os.path.join(BASE_DIR, 'logs')
    os.makedirs(log_dir, exist_ok=True)
    
    log_filename = os.path.join(log_dir, f"app_{datetime.now().strftime('%Y%m%d')}.log")
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

def registrar_operacion(usuario, operacion, detalles, nivel="INFO"):
    """Registra una operación en el log"""
    logger = logging.getLogger('Operaciones')
    
    mensaje = f"Usuario: {usuario} | Operación: {operacion} | Detalles: {detalles}"
    
    if nivel.upper() == "ERROR":
        logger.error(mensaje)
    elif nivel.upper() == "WARNING":
        logger.warning(mensaje)
    elif nivel.upper() == "DEBUG":
        logger.debug(mensaje)
    else:
        logger.info(mensaje)

def registrar_acceso(usuario, resultado, detalles=""):
    """Registra un intento de acceso al sistema"""
    logger = logging.getLogger('Accesos')
    mensaje = f"Usuario: {usuario} | Resultado: {resultado} | Detalles: {detalles}"
    logger.info(mensaje)

def registrar_error(excepcion, contexto="Desconocido", usuario="Sistema"):
    """Registra un error en el sistema"""
    logger = logging.getLogger('Errores')
    mensaje = f"Usuario: {usuario} | Contexto: {contexto} | Error: {str(excepcion)} | Tipo: {type(excepcion).__name__}"
    logger.error(mensaje)

# Inicializar logging
configurar_logs()