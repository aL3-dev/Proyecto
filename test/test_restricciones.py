#!/usr/bin/env python3
"""
Script de prueba para verificar que las restricciones de roles funcionan correctamente
"""

import sys
import os

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_restricciones():
    print("=== Prueba de Restricciones de Roles ===\n")
    
    # Importar módulos necesarios
    from utils.access_control import AccessControl
    
    print("1. Probando permisos para rol INVITADO_RESTRINGIDO:")
    rol_restringido = 'INVITADO_RESTRINGIDO'
    
    modulos = ['clientes', 'vehiculos', 'empleados', 'servicios', 'repuestos', 'cotizaciones', 'usuarios']
    acciones = ['create', 'read', 'update', 'delete']
    
    for modulo in modulos:
        print(f"  {modulo}:")
        for accion in acciones:
            tiene_permiso = AccessControl.verificar_acceso(rol_restringido, modulo, accion)
            estado = "SI" if tiene_permiso else "NO"
            print(f"    {accion}: {estado}")
    
    print("\n2. Probando permisos para rol INVITADO (sin restricciones):")
    rol_normal = 'INVITADO'
    
    for modulo in modulos:
        print(f"  {modulo}:")
        for accion in acciones:
            tiene_permiso = AccessControl.verificar_acceso(rol_normal, modulo, accion)
            estado = "SI" if tiene_permiso else "NO"
            print(f"    {accion}: {estado}")
    
    print("\n3. Probando permisos para rol ADMINISTRADOR:")
    rol_admin = 'ADMINISTRADOR'
    
    for modulo in modulos:
        print(f"  {modulo}:")
        for accion in acciones:
            tiene_permiso = AccessControl.verificar_acceso(rol_admin, modulo, accion)
            estado = "SI" if tiene_permiso else "NO"
            print(f"    {accion}: {estado}")
    
    print("\n4. Probando permisos para rol USUARIO:")
    rol_usuario = 'USUARIO'
    
    for modulo in modulos:
        print(f"  {modulo}:")
        for accion in acciones:
            tiene_permiso = AccessControl.verificar_acceso(rol_usuario, modulo, accion)
            estado = "SI" if tiene_permiso else "NO"
            print(f"    {accion}: {estado}")
    
    print("\n=== Fin de la prueba ===")
    print("\nResultados esperados:")
    print("- INVITADO_RESTRINGIDO: Solo debe tener permiso de 'read' en todos los módulos")
    print("- INVITADO: Debe tener todos los permisos (create, read, update, delete)")
    print("- ADMINISTRADOR: Debe tener todos los permisos (create, read, update, delete)")
    print("- USUARIO: Debe tener permisos limitados (read, update en algunos módulos)")

if __name__ == "__main__":
    test_restricciones()