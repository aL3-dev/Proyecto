"""
Archivo de configuración para activar/desactivar la autenticación
archivo: auth_config.py
"""

# Archivo de configuración para autenticación
# Cambie esta variable para activar/desactivar la autenticación en main.py
AUTENTICACION_ACTIVADA = False  # True para activar, False para desactivar

# Controla si se aplican restricciones de acceso cuando la autenticación está desactivada
# Si es True, el modo invitado tendrá restricciones reales (solo lectura)
# Si es False, el modo invitado podrá realizar todas las operaciones
RESTRICCIONES_INVITADO_ACTIVADAS = False  # True para restringir al invitado, False para permitir todas las operaciones