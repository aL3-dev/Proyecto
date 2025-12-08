#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script para probar la nueva estructura de la base de datos
"""

import os
import sys

# Añadir el directorio raíz al path para importar módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.init_db import init_db
from managers import clientes_manager, empleados_manager, vehiculos_manager, servicios_manager
from validaciones.validador_cliente import ValidadorCliente

def test_nueva_estructura():
    print("Inicializando base de datos...")
    init_db()
    print("Base de datos inicializada correctamente.")
    
    print("\n--- PRUEBA 1: Agregar cliente con teléfono ---")
    try:
        cliente_id = clientes_manager.agregar_cliente_validado_con_telefono(
            "Juan Pérez", 
            "Calle A, Zona B", 
            "72345678"
        )
        print(f"Cliente agregado exitosamente con ID: {cliente_id}")
        
        # Obtener cliente con teléfonos
        cliente_con_telefonos = clientes_manager.buscar_cliente_con_telefonos_por_id(cliente_id)
        print(f"Cliente obtenido: {dict(cliente_con_telefonos)}")
        
    except Exception as e:
        print(f"Error al agregar cliente: {e}")
    
    print("\n--- PRUEBA 2: Agregar vehículo con placa como clave primaria ---")
    try:
        vehiculo_id = vehiculos_manager.agregar_vehiculo(
            "ABC123", 
            "Toyota", 
            "Corolla", 
            2020, 
            cliente_id
        )
        print(f"Vehículo agregado exitosamente")
        
        # Buscar vehículo por placa
        vehiculo = vehiculos_manager.buscar_vehiculo_por_placa("ABC123")
        print(f"Vehículo obtenido por placa: {dict(vehiculo)}")
        
    except Exception as e:
        print(f"Error al agregar vehículo: {e}")
    
    print("\n--- PRUEBA 3: Agregar empleado con teléfono ---")
    try:
        empleado_id = empleados_manager.agregar_empleado_validado_con_telefono(
            "Carlos Rodríguez", 
            "Mecánico", 
            "73456789"
        )
        print(f"Empleado agregado exitosamente con ID: {empleado_id}")
        
        # Obtener empleado con teléfonos
        empleado_con_telefonos = empleados_manager.buscar_empleado_con_telefonos_por_id(empleado_id)
        print(f"Empleado obtenido: {dict(empleado_con_telefonos)}")
        
    except Exception as e:
        print(f"Error al agregar empleado: {e}")
    
    print("\n--- PRUEBA 4: Agregar servicio usando placa del vehículo ---")
    try:
        servicio_id = servicios_manager.agregar_servicio(
            "Cambio de aceite", 
            150.0, 
            "2023-12-08", 
            "ABC123",  # Usando placa del vehículo
            empleado_id
        )
        print(f"Servicio agregado exitosamente con ID: {servicio_id}")
        
        # Obtener servicio
        servicio = servicios_manager.buscar_servicio_por_id(servicio_id)
        print(f"Servicio obtenido: {dict(servicio)}")
        
    except Exception as e:
        print(f"Error al agregar servicio: {e}")
    
    print("\n--- PRUEBA 5: Listar clientes con teléfonos ---")
    try:
        clientes = clientes_manager.listar_clientes()
        print("Clientes con teléfonos:")
        for cliente in clientes:
            print(f"  - {dict(cliente)}")
    except Exception as e:
        print(f"Error al listar clientes: {e}")
    
    print("\n--- PRUEBA 6: Listar empleados con teléfonos ---")
    try:
        empleados = empleados_manager.listar_empleados()
        print("Empleados con teléfonos:")
        for empleado in empleados:
            print(f"  - {dict(empleado)}")
    except Exception as e:
        print(f"Error al listar empleados: {e}")
    
    print("\n--- PRUEBA 7: Actualizar vehículo cambiando placa ---")
    try:
        vehiculos_manager.actualizar_vehiculo("ABC123", "XYZ987", "Toyota", "Camry", 2021, cliente_id)
        print("Vehículo actualizado exitosamente")
        
        # Verificar que se haya actualizado
        vehiculo_actualizado = vehiculos_manager.buscar_vehiculo_por_placa("XYZ987")
        print(f"Vehículo actualizado: {dict(vehiculo_actualizado)}")
        
        # Asegurarse de que la antigua placa ya no exista
        vehiculo_antiguo = vehiculos_manager.buscar_vehiculo_por_placa("ABC123")
        if vehiculo_antiguo is None:
            print("La antigua placa ya no existe en la base de datos - correcto")
        else:
            print("La antigua placa aún existe - probablemente incorrecto")
        
    except Exception as e:
        print(f"Error al actualizar vehículo: {e}")
    
    print("\n--- PRUEBA 8: Actualizar cliente con nuevo teléfono ---")
    try:
        clientes_manager.actualizar_cliente_validado_con_telefono(cliente_id, "Ana García", "Calle C, Zona D", "78765432")
        print("Cliente actualizado exitosamente")
        
        # Verificar actualización
        cliente_actualizado = clientes_manager.buscar_cliente_con_telefonos_por_id(cliente_id)
        print(f"Cliente actualizado: {dict(cliente_actualizado)}")
        
    except Exception as e:
        print(f"Error al actualizar cliente: {e}")
    
    print("\n--- PRUEBA FINALIZADA ---")
    print("Si no hubo errores críticos, la nueva estructura parece estar funcionando correctamente.")

if __name__ == "__main__":
    test_nueva_estructura()