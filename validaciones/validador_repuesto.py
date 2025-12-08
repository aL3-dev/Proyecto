"""
Validador para la entidad Repuesto
archivo: validaciones/validador_repuesto.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorRepuesto(ValidadorBase):
    """Validador específico para datos de repuestos"""
    
    def validar_codigo_repuesto(self, codigo: str) -> bool:
        """Valida el código del repuesto"""
        if not self.validar_no_vacio(codigo):
            return False
        # Permitir letras, números y guiones
        import re
        patron = r'^[A-Z0-9\-]{3,20}$'
        return bool(re.match(patron, codigo.upper()))
    
    def validar_nombre_repuesto(self, nombre: str) -> bool:
        """Valida el nombre del repuesto"""
        if not self.validar_no_vacio(nombre):
            return False
        # Permitir letras, números, espacios y algunos caracteres especiales
        import re
        patron = r'^[a-zA-Z0-9\s\-\.\,]{2,100}$'
        return bool(re.match(patron, nombre))
    
    def validar_precio_repuesto(self, precio: float) -> bool:
        """Valida el precio del repuesto"""
        return self.validar_numero_positivo(precio)
    
    def validar_cantidad_repuesto(self, cantidad: int) -> bool:
        """Valida la cantidad del repuesto"""
        try:
            cantidad_int = int(cantidad)
            return cantidad_int >= 0  # Permitir 0 como cantidad válida
        except (ValueError, TypeError):
            return False
    
    def validar_proveedor_repuesto(self, proveedor: str) -> bool:
        """Valida el proveedor del repuesto"""
        if proveedor is None or proveedor.strip() == '':
            return True  # El proveedor puede ser opcional
        if not isinstance(proveedor, str):
            return False
        # Permitir nombres de proveedores comunes en Bolivia
        import re
        patron = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9\s\-\.\,\'&]{2,100}$'
        return bool(re.match(patron, proveedor)) and 2 <= len(proveedor) <= 100
    
    def validar_repuesto(self, repuesto_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de un repuesto"""
        errores = []
        
        # Validar código
        codigo = repuesto_data.get('codigo', '')
        if not self.validar_codigo_repuesto(codigo):
            errores.append("Código inválido. Debe contener entre 3 y 20 caracteres alfanuméricos y guiones")
        
        # Validar nombre
        nombre = repuesto_data.get('nombre', '')
        if not self.validar_nombre_repuesto(nombre):
            errores.append("Nombre inválido. Debe contener entre 2 y 100 caracteres alfanuméricos, espacios y caracteres especiales")
        
        # Validar precio
        precio = repuesto_data.get('precio', '')
        if not self.validar_precio_repuesto(precio):
            errores.append("Precio inválido. Debe ser un número positivo")
        
        # Validar cantidad
        cantidad = repuesto_data.get('cantidad', '')
        if not self.validar_cantidad_repuesto(cantidad):
            errores.append("Cantidad inválida. Debe ser un número entero no negativo")
        
        # Validar proveedor
        proveedor = repuesto_data.get('proveedor', '')
        if not self.validar_proveedor_repuesto(proveedor):
            errores.append("Proveedor inválido. Longitud mínima de 2 caracteres y máxima de 100 caracteres")
        
        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }