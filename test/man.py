# prueba_managers.py
from managers import (
    clientes_manager,
    vehiculos_manager,
    empleados_manager,
    servicios_manager,
    repuestos_manager,
    cotizaciones_manager
)
from database.init_db import init_db

# Inicializar la base de datos
init_db()

print("\n--- PRUEBA DE CLIENTES ---")
clientes_manager.agregar_cliente("Juan Perez", "Calle Falsa 123", "78945612")
clientes = clientes_manager.listar_clientes()
print("Clientes:", [dict(c) for c in clientes])

# Tomamos el ID del primer cliente para las relaciones
cliente_id = clientes[0]["id"]

print("\n--- PRUEBA DE VEHICULOS ---")
vehiculos_manager.agregar_vehiculo("ABC223", "Toyota", "Corolla", 2020, cliente_id)
vehiculos = vehiculos_manager.listar_vehiculos()
print("Vehículos:", [dict(v) for v in vehiculos])
vehiculo_id = vehiculos[0]["id"]

print("\n--- PRUEBA DE EMPLEADOS ---")
empleados_manager.agregar_empleado("Luis Gomez", "Mecánico", "65498732")
empleados = empleados_manager.listar_empleados()
print("Empleados:", [dict(e) for e in empleados])
empleado_id = empleados[0]["id"]

print("\n--- PRUEBA DE SERVICIOS ---")
servicios_manager.agregar_servicio("Cambio de aceite", 50.0, "2025-09-13", vehiculo_id, empleado_id)
servicios = servicios_manager.listar_servicios()
print("Servicios:", [dict(s) for s in servicios])
servicio_id = servicios[0]["id"]

print("\n--- PRUEBA DE REPUESTOS ---")
repuestos_manager.agregar_repuesto("R001", "Filtro de aceite", 10.0, 50, "Proveedor1")
repuestos = repuestos_manager.listar_repuestos()
print("Repuestos:", [dict(r) for r in repuestos])
repuesto_id = repuestos[0]["id"]

print("\n--- PRUEBA DE COTIZACIONES ---")
cotizaciones_manager.agregar_cotizacion("2025-09-13", cliente_id, 100.0)
cotizaciones = cotizaciones_manager.listar_cotizaciones()
print("Cotizaciones:", [dict(c) for c in cotizaciones])
cotizacion_id = cotizaciones[0]["id"]

print("\n--- PRUEBA DE ACTUALIZACION ---")
clientes_manager.actualizar_cliente(cliente_id, "Juan P.", "Calle Real 456", "11122233")
print("Cliente actualizado:", dict(clientes_manager.buscar_cliente_por_id(cliente_id)))

print("\n--- PRUEBA DE ELIMINACION ---")
clientes_manager.eliminar_cliente(cliente_id)
print("Clientes después de eliminación:", [dict(c) for c in clientes_manager.listar_clientes()])
