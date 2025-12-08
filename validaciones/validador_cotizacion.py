"""
Validador para la entidad Cotización
archivo: validaciones/validador_cotizacion.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorCotizacion(ValidadorBase):
    """Validador específico para datos de cotizaciones"""
    
    def validar_fecha_cotizacion(self, fecha: str) -> bool:
        """Valida la fecha de la cotización según formato boliviano"""
        if not self.validar_no_vacio(fecha):
            return False
        return self.validar_fecha_bolivia(fecha)
    
    def validar_cliente_id(self, cliente_id: int) -> bool:
        """Valida el ID del cliente relacionado"""
        return self.validar_entero_positivo(cliente_id)
    
    def validar_total_cotizacion(self, total: float) -> bool:
        """Valida el total de la cotización"""
        return self.validar_numero_positivo(total)
    
    def validar_cotizacion(self, cotizacion_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de una cotización"""
        errores = []
        
        # Validar fecha
        fecha = cotizacion_data.get('fecha', '')
        if not self.validar_fecha_cotizacion(fecha):
            errores.append("Fecha inválida. Debe tener formato YYYY-MM-DD y ser una fecha válida")
        
        # Validar ID del cliente
        cliente_id = cotizacion_data.get('cliente_id', '')
        if not self.validar_cliente_id(cliente_id):
            errores.append("ID de cliente inválido. Debe ser un número entero positivo")
        
        # Validar total
        total = cotizacion_data.get('total', '')
        if not self.validar_total_cotizacion(total):
            errores.append("Total inválido. Debe ser un número positivo")
        
        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }