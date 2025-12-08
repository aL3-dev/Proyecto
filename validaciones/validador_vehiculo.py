"""
Validador para la entidad Vehículo
archivo: validaciones/validador_vehiculo.py
"""

from .validador_base import ValidadorBase
from typing import Dict, Any, Optional


class ValidadorVehiculo(ValidadorBase):
    """Validador específico para datos de vehículos"""
    
    def validar_placa_vehiculo(self, placa: str) -> bool:
        """Valida la placa del vehículo según formato boliviano"""
        if not self.validar_no_vacio(placa):
            return False
        # Formato de placas en Bolivia:
        # Particulares: 3 letras seguidas de 3 o 4 dígitos (LLLNNN o LLLNNNN)
        # Oficiales: comienzan con 'B' o 'F' seguida de número
        # Diplomáticas: comienzan con 'CD'
        import re
        placa_upper = placa.upper().replace('-', '').replace(' ', '')

        # Formato para particulares: 3 letras + 3-4 números (por ejemplo, ABC123 o ABC1234)
        patron_particulares = r'^[A-Z]{3}\d{3,4}$'
        # Formato para oficiales: B o F + número (por ejemplo, B1234 o F1234)
        patron_oficiales = r'^[BF]\d{3,4}$'
        # Formato para diplomáticas: CD + número (por ejemplo, CD1234)
        patron_diplomaticas = r'^CD\d{3,4}$'

        return bool(re.match(patron_particulares, placa_upper) or
                   re.match(patron_oficiales, placa_upper) or
                   re.match(patron_diplomaticas, placa_upper))

    def validar_marca_vehiculo(self, marca: str) -> bool:
        """Valida la marca del vehículo"""
        if not self.validar_no_vacio(marca):
            return False
        # Permitir caracteres comunes en marcas de vehículos en Bolivia
        import re
        patron = r'^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ0-9\s\-\.\,]{2,50}$'
        return bool(re.match(patron, marca))

    def validar_modelo_vehiculo(self, modelo: str) -> bool:
        """Valida el modelo del vehículo"""
        if not self.validar_no_vacio(modelo):
            return False
        # Permitir números y letras en el modelo
        import re
        patron = r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑüÜ\s\-\.]{1,50}$'
        return bool(re.match(patron, modelo))

    def validar_anio_vehiculo(self, anio: int) -> bool:
        """Valida el año del vehículo"""
        try:
            anio_int = int(anio)
            # Validar que sea un año razonable (por ejemplo, entre 1900 y el próximo año)
            from datetime import datetime
            anio_actual = datetime.now().year
            return 1900 <= anio_int <= anio_actual + 1
        except (ValueError, TypeError):
            return False

    def validar_cliente_id(self, cliente_id: int) -> bool:
        """Valida el ID del cliente propietario"""
        return self.validar_entero_positivo(cliente_id)

    def validar_vehiculo(self, vehiculo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Valida todos los campos de un vehículo"""
        errores = []

        # Validar placa
        placa = vehiculo_data.get('placa', '')
        if not self.validar_placa_vehiculo(placa):
            errores.append("Placa inválida. Debe tener formato boliviano (por ejemplo: ABC123, ABC1234, B1234, F1234 o CD1234)")

        # Validar marca
        marca = vehiculo_data.get('marca', '')
        if not self.validar_marca_vehiculo(marca):
            errores.append("Marca inválida. Debe contener caracteres alfabéticos, espacios, números y caracteres especiales comunes")

        # Validar modelo
        modelo = vehiculo_data.get('modelo', '')
        if not self.validar_modelo_vehiculo(modelo):
            errores.append("Modelo inválido. Debe contener solo letras, números, espacios y caracteres especiales comunes, con longitud máxima de 50 caracteres")

        # Validar año
        anio = vehiculo_data.get('anio', '')
        if not self.validar_anio_vehiculo(anio):
            errores.append("Año inválido. Debe ser un número entre 1900 y el próximo año")

        # Validar ID del cliente
        cliente_id = vehiculo_data.get('cliente_id', '')
        if not self.validar_cliente_id(cliente_id):
            errores.append("ID de cliente inválido. Debe ser un número entero positivo")

        return {
            'es_valido': len(errores) == 0,
            'errores': errores
        }