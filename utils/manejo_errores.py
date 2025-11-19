# utils/manejo_errores.py
import functools
import traceback
from .logs import registrar_error

def manejar_excepcion(func):
    """Decorador para manejar excepciones de forma estándar"""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            error_msg = f"Error de validación en {func.__name__}: {str(e)}"
            print(error_msg)
            registrar_error(e, func.__name__, str(args))
            return None
        except Exception as e:
            error_msg = f"Error inesperado en {func.__name__}: {str(e)}"
            print(error_msg)
            registrar_error(e, func.__name__, f"{str(args)} - {str(kwargs)}")
            traceback.print_exc()  # Para debugging durante desarrollo
            return None
    return wrapper

class SistemaError(Exception):
    """Clase base para excepciones del sistema"""
    def __init__(self, mensaje, codigo_error=None):
        self.mensaje = mensaje
        self.codigo_error = codigo_error
        super().__init__(self.mensaje)

class ValidacionError(SistemaError):
    """Excepción para errores de validación"""
    def __init__(self, mensaje, campo=None):
        self.campo = campo
        super().__init__(mensaje, "VALIDATION_ERROR")

class ConexionError(SistemaError):
    """Excepción para errores de conexión a la base de datos"""
    def __init__(self, mensaje):
        super().__init__(mensaje, "CONNECTION_ERROR")

def validar_estado_bd():
    """Valida que la base de datos esté accesible"""
    from database.conexion import get_connection
    
    try:
        conn = get_connection()
        conn.execute("SELECT 1")
        conn.close()
        return True
    except Exception as e:
        registrar_error(e, "Validar BD", "Verificación de estado de la base de datos")
        return False