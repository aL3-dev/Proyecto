"""
Validador para la entidad Empleado
archivo: validaciones/validador_empleado.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorEmpleado(ValidadorBase):
    """Validador específico para datos de empleados"""
    
    def validar_nombre_empleado(self, nombre: str) -> bool:
        """Valida el nombre del empleado"""
        if not self.validar_no_vacio(nombre):
            return False
        return self.validar_nombre_bolivia(nombre)

    def validar_especialidad_empleado(self, especialidad: str) -> bool:
        """Valida la especialidad del empleado"""
        if not self.validar_no_vacio(especialidad):
            return False
        # Permitir letras, espacios y caracteres especiales comunes en Bolivia
        import re
        patron = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9\s\-\.\,]{2,100}$'
        return bool(re.match(patron, especialidad))

    def validar_telefono_empleado(self, telefono: str) -> bool:
        """Valida el teléfono del empleado"""
        if telefono is None or telefono.strip() == '':
            return True  # El teléfono puede ser opcional
        return self.validar_celular_bolivia(telefono) or self.validar_telefono_fijo_bolivia(telefono)

    def validar_empleado(self, empleado_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de un empleado"""
        errores = []

        # Validar nombre
        nombre = empleado_data.get('nombre', '')
        if not self.validar_nombre_empleado(nombre):
            errores.append("Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")

        # Validar especialidad
        especialidad = empleado_data.get('especialidad', '')
        if not self.validar_especialidad_empleado(especialidad):
            errores.append("Especialidad inválida. Longitud mínima de 2 caracteres y máxima de 100 caracteres")

        # Validar teléfono
        telefono = empleado_data.get('telefono', '')
        if telefono and telefono.strip() and not self.validar_telefono_empleado(telefono):
            errores.append("Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")

        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }