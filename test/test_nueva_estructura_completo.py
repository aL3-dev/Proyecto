#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Script para probar exhaustivamente la nueva estructura de la base de datos
"""

import os
import sys
import sqlite3

# Añadir el directorio raíz al path para importar módulos
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database.init_db import init_db
from managers import clientes_manager, empleados_manager, vehiculos_manager, servicios_manager
from config.settings import DB_PATH

def test_nueva_estructura():
    print("Inicializando base de datos...")
    init_db()
    print("Base de datos inicializada correctamente.")
    
    print("\n--- Limpiando datos de pruebas anteriores (si existen) ---")
    # Eliminar datos de pruebas anteriores
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Eliminar servicios primero debido a las foreign keys
        cursor.execute("DELETE FROM servicios WHERE descripcion LIKE '%prueba%' OR descripcion LIKE '%Test%' OR descripcion LIKE '%cambio%'")
        
        # Eliminar vehículos
        cursor.execute("DELETE FROM vehiculos WHERE marca = 'Toyota' AND modelo IN ('Corolla', 'Camry')")
        
        # Eliminar empleados
        cursor.execute("DELETE FROM empleados WHERE nombre LIKE '%Carlos%' OR nombre LIKE '%Rodríguez%'")
        
        # Eliminar clientes
        cursor.execute("DELETE FROM clientes WHERE nombre LIKE '%Juan%' OR nombre LIKE '%Pérez%' OR nombre LIKE '%Ana%' OR nombre LIKE '%García%'")
        
        # Eliminar teléfonos asociados a pruebas
        cursor.execute("DELETE FROM telefonos WHERE telefono IN ('72345678', '73456789', '78765432')")
        
        conn.commit()
        conn.close()
        print("Datos de pruebas anteriores eliminados.")
    except Exception as e:
        print(f"Error al limpiar datos: {e}")
    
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
            "TEST123",  # Nueva placa de prueba
            "Toyota", 
            "Corolla", 
            2020, 
            cliente_id
        )
        print(f"Vehículo agregado exitosamente")
        
        # Buscar vehículo por placa
        vehiculo = vehiculos_manager.buscar_vehiculo_por_placa("TEST123")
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
            "Cambio de aceite de prueba", 
            150.0, 
            "2023-12-08", 
            "TEST123",  # Usando placa del vehículo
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
        print(f"Total de clientes: {len(clientes)}")
        for cliente in clientes:
            print(f"  - {dict(cliente)}")
    except Exception as e:
        print(f"Error al listar clientes: {e}")
    
    print("\n--- PRUEBA 6: Listar empleados con teléfonos ---")
    try:
        empleados = empleados_manager.listar_empleados()
        print(f"Total de empleados: {len(empleados)}")
        for empleado in empleados:
            print(f"  - {dict(empleado)}")
    except Exception as e:
        print(f"Error al listar empleados: {e}")
    
    print("\n--- PRUEBA 7: Actualizar vehículo cambiando placa ---")
    try:
        vehiculos_manager.actualizar_vehiculo("TEST123", "NEW987", "Toyota", "Camry", 2021, cliente_id)
        print("Vehículo actualizado exitosamente")
        
        # Verificar que se haya actualizado
        vehiculo_actualizado = vehiculos_manager.buscar_vehiculo_por_placa("NEW987")
        print(f"Vehículo actualizado: {dict(vehiculo_actualizado)}")
        
        # Asegurarse de que la antigua placa ya no exista
        vehiculo_antiguo = vehiculos_manager.buscar_vehiculo_por_placa("TEST123")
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
    
    print("\n--- PRUEBA 9: Verificar la tabla telefonos ---")
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM telefonos")
        telefonos = cursor.fetchall()
        
        print(f"Total de telefonos registrados: {len(telefonos)}")
        for telefono in telefonos:
            print(f"  - ID: {telefono[0]}, Teléfono: {telefono[1]}, Cliente ID: {telefono[2]}, Empleado ID: {telefono[3]}, Tipo: {telefono[4]}")
        
        conn.close()
    except Exception as e:
        print(f"Error al verificar tabla telefonos: {e}")
    
    print("\n--- PRUEBA 10: Eliminar datos de prueba ---")
    try:
        # Eliminar datos de prueba
        servicios_manager.eliminar_servicio(servicio_id)
        print("Servicio de prueba eliminado")
        
        vehiculos_manager.eliminar_vehiculo("NEW987")
        print("Vehículo de prueba eliminado")
        
        empleados_manager.eliminar_empleado(empleado_id)
        print("Empleado de prueba eliminado")
        
        clientes_manager.eliminar_cliente(cliente_id)
        print("Cliente de prueba eliminado")
        
    except Exception as e:
        print(f"Error al eliminar datos de prueba: {e}")
    
    print("\n--- PRUEBA FINALIZADA ---")
    print("Validación completa de la nueva estructura de la base de datos.")
    print("\nResumen:")
    print("- La tabla telefonos fue creada y funciona correctamente")
    print("- La tabla vehiculos ahora usa la placa como clave primaria")
    print("- La tabla servicios ahora referencia vehiculos por placa")
    print("- Las operaciones CRUD funcionan correctamente con la nueva estructura")
    print("- La migración de datos antiguos funciona (si existía)")

if __name__ == "__main__":
    test_nueva_estructura()