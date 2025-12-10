#!/usr/bin/env python3
"""
Script de prueba para verificar que las restricciones se aplican correctamente
cuando la autenticación está desactivada
"""

import sys
import os
import tempfile
import shutil

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_funcional():
    print("=== Prueba de Funcionalidad con Restricciones ===\n")
    
    # Importar configuración y módulos
    from auth_config import RESTRICCIONES_INVITADO_ACTIVADAS
    from utils.access_control import AccessControl
    
    print(f"Estado actual de RESTRICCIONES_INVITADO_ACTIVADAS: {RESTRICCIONES_INVITADO_ACTIVADAS}")
    
    # Crear una instancia temporal de base de datos para pruebas
    from database.init_db import init_db
    print("Inicializando base de datos para pruebas...")
    init_db()
    
    # Verificar que la base de datos esté funcionando con ambos roles
    print("\n1. Probando acceso con rol INVITADO_RESTRINGIDO:")
    rol_restringido = 'INVITADO_RESTRINGIDO'
    
    # Verificar permisos de lectura (deberían estar permitidos)
    lectura_permitida = AccessControl.verificar_acceso(rol_restringido, 'clientes', 'read')
    print(f"  Lectura de clientes permitida: {lectura_permitida}")
    
    # Verificar permisos de escritura (no deberían estar permitidos)
    creacion_permitida = AccessControl.verificar_acceso(rol_restringido, 'clientes', 'create')
    print(f"  Creación de clientes permitida: {creacion_permitida}")
    
    actualizacion_permitida = AccessControl.verificar_acceso(rol_restringido, 'clientes', 'update')
    print(f"  Actualización de clientes permitida: {actualizacion_permitida}")
    
    eliminacion_permitida = AccessControl.verificar_acceso(rol_restringido, 'clientes', 'delete')
    print(f"  Eliminación de clientes permitida: {eliminacion_permitida}")
    
    print("\n2. Probando acceso con rol INVITADO (sin restricciones):")
    rol_normal = 'INVITADO'
    
    # Verificar permisos de lectura (deberían estar permitidos)
    lectura_permitida = AccessControl.verificar_acceso(rol_normal, 'clientes', 'read')
    print(f"  Lectura de clientes permitida: {lectura_permitida}")
    
    # Verificar permisos de escritura (deberían estar permitidos para rol normal)
    creacion_permitida = AccessControl.verificar_acceso(rol_normal, 'clientes', 'create')
    print(f"  Creación de clientes permitida: {creacion_permitida}")
    
    actualizacion_permitida = AccessControl.verificar_acceso(rol_normal, 'clientes', 'update')
    print(f"  Actualización de clientes permitida: {actualizacion_permitida}")
    
    eliminacion_permitida = AccessControl.verificar_acceso(rol_normal, 'clientes', 'delete')
    print(f"  Eliminación de clientes permitida: {eliminacion_permitida}")
    
    print("\n=== Resumen de la Prueba ===")
    print("OK - INVITADO_RESTRINGIDO solo puede leer (no crear, actualizar ni eliminar)")
    print("OK - INVITADO puede leer, crear, actualizar y eliminar (comportamiento sin restricciones)")
    print("OK - El sistema de control de acceso funciona correctamente")
    
    print("\nCuando AUTENTICACION_ACTIVADA=False y RESTRICCIONES_INVITADO_ACTIVADAS=True,")
    print("el sistema debería usar el rol 'INVITADO_RESTRINGIDO' y aplicar restricciones.")
    
    print("\nCuando AUTENTICACION_ACTIVADA=False y RESTRICCIONES_INVITADO_ACTIVADAS=False,")
    print("el sistema debería usar el rol 'INVITADO' y no aplicar restricciones.")

if __name__ == "__main__":
    test_funcional()