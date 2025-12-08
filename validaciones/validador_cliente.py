"""
Validador para la entidad Cliente
archivo: validaciones/validador_cliente.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorCliente(ValidadorBase):
    """Validador específico para datos de clientes"""
    
    def validar_nombre_cliente(self, nombre: str) -> bool:
        """Valida el nombre del cliente"""
        if not self.validar_no_vacio(nombre):
            return False
        return self.validar_nombre_bolivia(nombre)

    def validar_direccion_cliente(self, direccion: str) -> bool:
        """Valida la dirección del cliente"""
        if direccion is None:
            return True  # La dirección puede ser opcional
        if not isinstance(direccion, str):
            return False
        # Permitir direcciones vacías, pero con longitud razonable si se proporciona
        return 2 <= len(direccion) <= 200

    def validar_telefono_cliente(self, telefono: str) -> bool:
        """Valida el teléfono del cliente"""
        if telefono is None or telefono.strip() == '':
            return True  # El teléfono puede ser opcional
        return self.validar_celular_bolivia(telefono) or self.validar_telefono_fijo_bolivia(telefono)

    def validar_cliente(self, cliente_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de un cliente"""
        errores = []

        # Validar nombre
        nombre = cliente_data.get('nombre', '')
        if not self.validar_nombre_cliente(nombre):
            errores.append("Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")

        # Validar dirección
        direccion = cliente_data.get('direccion', '')
        if not self.validar_direccion_cliente(direccion):
            if direccion and direccion.strip():
                errores.append("Dirección inválida. Longitud debe estar entre 2 y 200 caracteres")
            # Si la dirección está vacía, se permite

        # Validar teléfono
        telefono = cliente_data.get('telefono', '')
        if telefono and telefono.strip() and not self.validar_telefono_cliente(telefono):
            errores.append("Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")

        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }