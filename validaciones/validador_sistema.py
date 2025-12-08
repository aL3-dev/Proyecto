"""
Validador general del sistema
archivo: validaciones/validador_sistema.py
"""

from .validador_cliente import ValidadorCliente
from .validador_vehiculo import ValidadorVehiculo
from .validador_empleado import ValidadorEmpleado
from .validador_repuesto import ValidadorRepuesto
from .validador_servicio import ValidadorServicio
from .validador_cotizacion import ValidadorCotizacion


class ValidadorSistema:
    """Clase que agrupa todos los validadores del sistema"""
    
    def __init__(self):
        self.cliente = ValidadorCliente()
        self.vehiculo = ValidadorVehiculo()
        self.empleado = ValidadorEmpleado()
        self.repuesto = ValidadorRepuesto()
        self.servicio = ValidadorServicio()
        self.cotizacion = ValidadorCotizacion()
    
    def validar_datos(self, entidad: str, datos: dict) -> dict:
        """Método general para validar datos de cualquier entidad"""
        validadores = {
            'cliente': self.cliente,
            'vehiculo': self.vehiculo,
            'empleado': self.empleado,
            'repuesto': self.repuesto,
            'servicio': self.servicio,
            'cotizacion': self.cotizacion
        }
        
        if entidad.lower() not in validadores:
            return {
                'es_valido': False,
                'errores': [f"Entidad '{entidad}' no es válida para validación"]
            }
        
        validador = validadores[entidad.lower()]
        metodo_validacion = getattr(validador, f'validar_{entidad.lower()}', None)
        
        if metodo_validacion is None:
            return {
                'es_valido': False,
                'errores': [f"No se encontró método de validación para la entidad '{entidad}'"]
            }
        
        return metodo_validacion(datos)