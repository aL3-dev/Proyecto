#!/usr/bin/env python3
"""
Script de prueba para verificar que el rol INVITADO tiene solo permisos de lectura
"""

import sys
import os

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_invitado_readonly():
    print("=== Prueba de Rol INVITADO con solo permisos de lectura ===\n")
    
    # Importar módulos necesarios
    from utils.access_control import AccessControl
    
    print("1. Probando permisos para rol INVITADO:")
    rol_invitado = 'INVITADO'
    
    modulos = ['clientes', 'vehiculos', 'empleados', 'servicios', 'repuestos', 'cotizaciones', 'usuarios']
    acciones = ['create', 'read', 'update', 'delete']
    
    for modulo in modulos:
        print(f"  {modulo}:")
        for accion in acciones:
            tiene_permiso = AccessControl.verificar_acceso(rol_invitado, modulo, accion)
            estado = "SI" if tiene_permiso else "NO"
            print(f"    {accion}: {estado}")
    
    print("\n2. Verificando que INVITADO solo tiene permisos de lectura:")
    
    todos_correctos = True
    for modulo in modulos:
        for accion in ['create', 'update', 'delete']:
            tiene_permiso = AccessControl.verificar_acceso(rol_invitado, modulo, accion)
            if tiene_permiso:
                print(f"    ERROR: {modulo} {accion} debería ser NO")
                todos_correctos = False
            else:
                print(f"    OK: {modulo} {accion} es NO")
        
        # Verificar que read sí esté permitido
        tiene_lectura = AccessControl.verificar_acceso(rol_invitado, modulo, 'read')
        if tiene_lectura:
            print(f"    OK: {modulo} read es SI")
        else:
            print(f"    ERROR: {modulo} read debería ser SI")
            todos_correctos = False
    
    print(f"\n3. Resultado final: {'TODOS LOS PERMISOS CORRECTOS' if todos_correctos else 'HAY PERMISOS INCORRECTOS'}")
    
    print("\nConfiguracion actual:")
    print("- AUTENTICACION_ACTIVADA=False + RESTRICCIONES_INVITADO_ACTIVADAS=True -> INVITADO_RESTRINGIDO (solo lectura)")
    print("- AUTENTICACION_ACTIVADA=False + RESTRICCIONES_INVITADO_ACTIVADAS=False -> INVITADO (solo lectura tambien)")

if __name__ == "__main__":
    test_invitado_readonly()