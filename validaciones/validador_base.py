"""
Clase base para validaciones de datos
archivo: validaciones/validador_base.py
"""

import re
from typing import Any, List, Optional


class ValidadorBase:
    """Clase base para todos los validadores del sistema"""
    
    def validar_longitud(self, valor: str, minimo: int = 0, maximo: int = None) -> bool:
        """Valida la longitud de una cadena"""
        if not isinstance(valor, str):
            return False
        
        longitud = len(valor)
        if longitud < minimo:
            return False
        
        if maximo is not None and longitud > maximo:
            return False
            
        return True

    def validar_formato_email(self, email: str) -> bool:
        """Valida el formato de un email"""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(patron, email) is not None

    def validar_formato_telefono(self, telefono: str) -> bool:
        """Valida el formato de un teléfono (solo números y algunos caracteres especiales)"""
        # Permite números, espacios, guiones, paréntesis y signo más
        patron = r'^[0-9\+\-\s\(\)]{7,15}$'
        return re.match(patron, telefono) is not None

    def validar_fecha(self, fecha: str) -> bool:
        """Valida el formato de una fecha (YYYY-MM-DD)"""
        patron = r'^\d{4}-\d{2}-\d{2}$'
        if not re.match(patron, fecha):
            return False
        
        # Verificar si es una fecha válida
        try:
            from datetime import datetime
            datetime.strptime(fecha, '%Y-%m-%d')
            return True
        except ValueError:
            return False

    def validar_numero_positivo(self, valor: Any) -> bool:
        """Valida que un valor sea un número positivo"""
        try:
            numero = float(valor)
            return numero > 0
        except (ValueError, TypeError):
            return False

    def validar_entero_positivo(self, valor: Any) -> bool:
        """Valida que un valor sea un entero positivo"""
        try:
            numero = int(valor)
            return numero > 0
        except (ValueError, TypeError):
            return False

    def validar_rango_numerico(self, valor: Any, minimo: float = None, maximo: float = None) -> bool:
        """Valida que un valor esté dentro de un rango numérico"""
        try:
            numero = float(valor)
            if minimo is not None and numero < minimo:
                return False
            if maximo is not None and numero > maximo:
                return False
            return True
        except (ValueError, TypeError):
            return False

    def validar_no_vacio(self, valor: Any) -> bool:
        """Valida que un valor no sea vacío o None"""
        if valor is None:
            return False
        if isinstance(valor, str) and valor.strip() == '':
            return False
        return True

    def validar_opciones_validas(self, valor: Any, opciones_validas: List[Any]) -> bool:
        """Valida que un valor esté dentro de una lista de opciones válidas"""
        return valor in opciones_validas

    def validar_nombre(self, nombre: str) -> bool:
        """Valida que un nombre contenga solo caracteres alfabéticos, espacios y apóstrofes"""
        if not isinstance(nombre, str) or len(nombre.strip()) == 0:
            return False

        patron = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s'\.]{2,50}$"
        return bool(re.match(patron, nombre))

    def validar_nombre_bolivia(self, nombre: str) -> bool:
        """Valida que un nombre cumpla con los patrones bolivianos"""
        if not isinstance(nombre, str) or len(nombre.strip()) == 0:
            return False

        nombre_limpio = nombre.strip()

        # En Bolivia, los nombres no deben contener números ni caracteres especiales excepto apóstrofes, puntos y espacios
        # Se permiten caracteres acentuados del español
        # Verificar cada carácter individualmente para mayor precisión
        caracteres_permitidos = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZáéíóúÁÉÍÓÚñÑüÜ .'")

        for caracter in nombre_limpio:
            if caracter not in caracteres_permitidos:
                return False

        # Verificar longitud
        if len(nombre_limpio) < 2 or len(nombre_limpio) > 100:
            return False

        return True

    def validar_celular_bolivia(self, telefono: str) -> bool:
        """Valida el formato de un número de celular boliviano"""
        if not isinstance(telefono, str):
            return False

        # Limpiar el teléfono de espacios, guiones y paréntesis
        telefono_limpio = re.sub(r'[\s\-\(\)\+]', '', telefono)

        # En Bolivia, los números de celular comienzan con 6, 7 o 16 seguido de 7 dígitos
        # Puede tener 8 dígitos (6, 7) o 9 dígitos (16) o con código de país
        patron = r'^(?:\+591|591|00591)?[67]\d{7}$|^(?:\+591|591|00591)?16\d{7}$'
        return bool(re.match(patron, telefono_limpio))

    def validar_telefono_fijo_bolivia(self, telefono: str) -> bool:
        """Valida el formato de un número de teléfono fijo boliviano"""
        if not isinstance(telefono, str):
            return False

        # Limpiar el teléfono de espacios, guiones y paréntesis
        telefono_limpio = re.sub(r'[\s\-\(\)\+]', '', telefono)

        # En Bolivia, los teléfonos fijos tienen 7 u 8 dígitos, dependiendo de la ciudad
        # Pueden tener código de área precedido de +591, 591, 00591 o sin código
        patron = r'^(?:\+591|591|00591)?(?:2\d{6,7}|3\d{6,7}|4\d{6,7}|5\d{6,7}|9\d{6,7})$'
        return bool(re.match(patron, telefono_limpio))

    def validar_ci_bolivia(self, ci: str) -> bool:
        """Valida el formato de un Carnet de Identidad boliviano"""
        if not isinstance(ci, str):
            return False

        # Limpiar el CI de espacios, guiones y puntos
        ci_limpio = re.sub(r'[\s\-.]', '', ci)

        # En Bolivia, el CI típicamente tiene entre 4 y 8 dígitos, a veces con extensión
        patron = r'^\d{4,8}(?:[A-Z]{1,3})?$'
        return bool(re.match(patron, ci_limpio))

    def validar_fecha_bolivia(self, fecha: str) -> bool:
        """Valida el formato de una fecha en formato DD/MM/AAAA o YYYY-MM-DD"""
        patron_ddmmyyyy = r'^\d{2}/\d{2}/\d{4}$'
        patron_yyyymmdd = r'^\d{4}-\d{2}-\d{2}$'

        if re.match(patron_ddmmyyyy, fecha):
            formato_fecha = '%d/%m/%Y'
        elif re.match(patron_yyyymmdd, fecha):
            formato_fecha = '%Y-%m-%d'
        else:
            return False

        try:
            from datetime import datetime
            datetime.strptime(fecha, formato_fecha)
            return True
        except ValueError:
            return False