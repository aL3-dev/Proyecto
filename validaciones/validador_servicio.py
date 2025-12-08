"""
Validador para la entidad Servicio
archivo: validaciones/validador_servicio.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorServicio(ValidadorBase):
    """Validador específico para datos de servicios"""
    
    def validar_descripcion_servicio(self, descripcion: str) -> bool:
        """Valida la descripción del servicio"""
        if not self.validar_no_vacio(descripcion):
            return False
        # Permitir descripciones con longitud razonable
        return 5 <= len(descripcion) <= 500
    
    def validar_costo_servicio(self, costo: float) -> bool:
        """Valida el costo del servicio"""
        return self.validar_numero_positivo(costo)
    
    def validar_fecha_servicio(self, fecha: str) -> bool:
        """Valida la fecha del servicio según formato boliviano"""
        if not self.validar_no_vacio(fecha):
            return False
        return self.validar_fecha_bolivia(fecha)
    
    def validar_vehiculo_id(self, vehiculo_id: int) -> bool:
        """Valida el ID del vehículo relacionado"""
        return self.validar_entero_positivo(vehiculo_id)
    
    def validar_empleado_id(self, empleado_id: int) -> bool:
        """Valida el ID del empleado relacionado"""
        return self.validar_entero_positivo(empleado_id)
    
    def validar_servicio(self, servicio_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de un servicio"""
        errores = []
        
        # Validar descripción
        descripcion = servicio_data.get('descripcion', '')
        if not self.validar_descripcion_servicio(descripcion):
            errores.append("Descripción inválida. Debe tener entre 5 y 500 caracteres")
        
        # Validar costo
        costo = servicio_data.get('costo', '')
        if not self.validar_costo_servicio(costo):
            errores.append("Costo inválido. Debe ser un número positivo")
        
        # Validar fecha
        fecha = servicio_data.get('fecha', '')
        if not self.validar_fecha_servicio(fecha):
            errores.append("Fecha inválida. Debe tener formato YYYY-MM-DD y ser una fecha válida")
        
        # Validar ID del vehículo
        vehiculo_id = servicio_data.get('vehiculo_id', '')
        if not self.validar_vehiculo_id(vehiculo_id):
            errores.append("ID de vehículo inválido. Debe ser un número entero positivo")
        
        # Validar ID del empleado
        empleado_id = servicio_data.get('empleado_id', '')
        if not self.validar_empleado_id(empleado_id):
            errores.append("ID de empleado inválido. Debe ser un número entero positivo")
        
        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }