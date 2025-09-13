# tui/menu.py

from managers import clientes_manager
def menu_clientes():
    while True:
        print("\n--- MENÚ CLIENTES ---")
        print("1. Agregar cliente")
        print("2. Listar clientes")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            clientes_manager.agregar_cliente(nombre, direccion, telefono)
            print("Cliente agregado exitosamente.")

        elif opcion == "2":
            clientes = clientes_manager.listar_clientes()
            print("\nClientes registrados:")
            for c in clientes:
                print(dict(c))

        elif opcion == "3":
            cliente_id = int(input("ID del cliente a actualizar: "))
            nombre = input("Nuevo nombre: ")
            direccion = input("Nueva dirección: ")
            telefono = input("Nuevo teléfono: ")
            clientes_manager.actualizar_cliente(cliente_id, nombre, direccion, telefono)
            print("Cliente actualizado exitosamente.")

        elif opcion == "4":
            cliente_id = int(input("ID del cliente a eliminar: "))
            clientes_manager.eliminar_cliente(cliente_id)
            print("Cliente eliminado exitosamente.")

        elif opcion == "0":
            break

        else:
            print("Opción inválida. Intente de nuevo.")
            
# Menú vehículos
from managers import vehiculos_manager
def menu_vehiculos():
    while True:
        print("\n--- MENÚ VEHÍCULOS ---")
        print("1. Agregar vehículo")
        print("2. Listar vehículos")
        print("3. Actualizar vehículo")
        print("4. Eliminar vehículo")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # Mostrar clientes existentes
            clientes = clientes_manager.listar_clientes()
            if not clientes:
                print("No hay clientes registrados. Primero agregue un cliente.")
                continue
            print("\nClientes disponibles:")
            for c in clientes:
                print(f"ID: {c['id']}, Nombre: {c['nombre']}")
            cliente_id = int(input("Seleccione ID del cliente propietario: "))

            placa = input("Placa: ")
            marca = input("Marca: ")
            modelo = input("Modelo: ")
            anio = int(input("Año: "))
            vehiculos_manager.agregar_vehiculo(placa, marca, modelo, anio, cliente_id)
            print("Vehículo agregado exitosamente.")

        elif opcion == "2":
            vehiculos = vehiculos_manager.listar_vehiculos()
            print("\nVehículos registrados:")
            for v in vehiculos:
                print(dict(v))

        elif opcion == "3":
            vehiculo_id = int(input("ID del vehículo a actualizar: "))
            placa = input("Nueva placa: ")
            marca = input("Nueva marca: ")
            modelo = input("Nuevo modelo: ")
            anio = int(input("Nuevo año: "))
            # Reasignar cliente si se desea
            clientes = clientes_manager.listar_clientes()
            for c in clientes:
                print(f"ID: {c['id']}, Nombre: {c['nombre']}")
            cliente_id = int(input("Nuevo ID del cliente propietario: "))
            vehiculos_manager.actualizar_vehiculo(vehiculo_id, placa, marca, modelo, anio, cliente_id)
            print("Vehículo actualizado exitosamente.")

        elif opcion == "4":
            vehiculo_id = int(input("ID del vehículo a eliminar: "))
            vehiculos_manager.eliminar_vehiculo(vehiculo_id)
            print("Vehículo eliminado exitosamente.")

        elif opcion == "0":
            break

        else:
            print("Opción inválida. Intente de nuevo.")
            
# Menú empleados
from managers import empleados_manager
def menu_empleados():
    while True:
        print("\n--- MENÚ EMPLEADOS ---")
        print("1. Agregar empleado")
        print("2. Listar empleados")
        print("3. Actualizar empleado")
        print("4. Eliminar empleado")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            especialidad = input("Especialidad: ")
            telefono = input("Teléfono: ")
            empleados_manager.agregar_empleado(nombre, especialidad, telefono)
            print("Empleado agregado exitosamente.")

        elif opcion == "2":
            empleados = empleados_manager.listar_empleados()
            for e in empleados:
                print(dict(e))

        elif opcion == "3":
            empleado_id = int(input("ID del empleado a actualizar: "))
            nombre = input("Nuevo nombre: ")
            especialidad = input("Nueva especialidad: ")
            telefono = input("Nuevo teléfono: ")
            empleados_manager.actualizar_empleado(empleado_id, nombre, especialidad, telefono)
            print("Empleado actualizado exitosamente.")

        elif opcion == "4":
            empleado_id = int(input("ID del empleado a eliminar: "))
            empleados_manager.eliminar_empleado(empleado_id)
            print("Empleado eliminado exitosamente.")

        elif opcion == "0":
            break

# Menú servicios
from managers import servicios_manager
def menu_servicios():
    while True:
        print("\n--- MENÚ SERVICIOS ---")
        print("1. Agregar servicio")
        print("2. Listar servicios")
        print("3. Actualizar servicio")
        print("4. Eliminar servicio")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            vehiculos = vehiculos_manager.listar_vehiculos()
            if not vehiculos:
                print("No hay vehículos. Primero agregue un vehículo.")
                continue
            print("Vehículos disponibles:")
            for v in vehiculos:
                print(f"ID: {v['id']}, Placa: {v['placa']}")
            vehiculo_id = int(input("Seleccione ID del vehículo: "))

            empleados = empleados_manager.listar_empleados()
            if not empleados:
                print("No hay empleados. Primero agregue un empleado.")
                continue
            print("Empleados disponibles:")
            for e in empleados:
                print(f"ID: {e['id']}, Nombre: {e['nombre']}")
            empleado_id = int(input("Seleccione ID del empleado: "))

            descripcion = input("Descripción: ")
            costo = float(input("Costo: "))
            fecha = input("Fecha (YYYY-MM-DD): ")
            servicios_manager.agregar_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id)
            print("Servicio agregado exitosamente.")

        elif opcion == "2":
            servicios = servicios_manager.listar_servicios()
            for s in servicios:
                print(dict(s))

        elif opcion == "3":
            servicio_id = int(input("ID del servicio a actualizar: "))
            descripcion = input("Nueva descripción: ")
            costo = float(input("Nuevo costo: "))
            fecha = input("Nueva fecha (YYYY-MM-DD): ")
            # Seleccionar vehículo y empleado de nuevo
            vehiculo_id = int(input("ID del vehículo: "))
            empleado_id = int(input("ID del empleado: "))
            servicios_manager.actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_id, empleado_id)
            print("Servicio actualizado exitosamente.")

        elif opcion == "4":
            servicio_id = int(input("ID del servicio a eliminar: "))
            servicios_manager.eliminar_servicio(servicio_id)
            print("Servicio eliminado exitosamente.")

        elif opcion == "0":
            break

# Menú repuestos
from managers import repuestos_manager
def menu_repuestos():
    while True:
        print("\n--- MENÚ REPUESTOS ---")
        print("1. Agregar repuesto")
        print("2. Listar repuestos")
        print("3. Actualizar repuesto")
        print("4. Eliminar repuesto")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))
            proveedor = input("Proveedor: ")
            repuestos_manager.agregar_repuesto(codigo, nombre, precio, cantidad, proveedor)
            print("Repuesto agregado exitosamente.")

        elif opcion == "2":
            repuestos = repuestos_manager.listar_repuestos()
            for r in repuestos:
                print(dict(r))

        elif opcion == "3":
            repuesto_id = int(input("ID del repuesto a actualizar: "))
            codigo = input("Nuevo código: ")
            nombre = input("Nuevo nombre: ")
            precio = float(input("Nuevo precio: "))
            cantidad = int(input("Nueva cantidad: "))
            proveedor = input("Nuevo proveedor: ")
            repuestos_manager.actualizar_repuesto(repuesto_id, codigo, nombre, precio, cantidad, proveedor)
            print("Repuesto actualizado exitosamente.")

        elif opcion == "4":
            repuesto_id = int(input("ID del repuesto a eliminar: "))
            repuestos_manager.eliminar_repuesto(repuesto_id)
            print("Repuesto eliminado exitosamente.")

        elif opcion == "0":
            break

# Menú cotizaciones
from managers import cotizaciones_manager
def menu_cotizaciones():
    while True:
        print("\n--- MENÚ COTIZACIONES ---")
        print("1. Agregar cotización")
        print("2. Listar cotizaciones")
        print("3. Actualizar cotización")
        print("4. Eliminar cotización")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            clientes = clientes_manager.listar_clientes()
            if not clientes:
                print("No hay clientes. Primero agregue un cliente.")
                continue
            print("Clientes disponibles:")
            for c in clientes:
                print(f"ID: {c['id']}, Nombre: {c['nombre']}")
            cliente_id = int(input("Seleccione ID del cliente: "))
            fecha = input("Fecha (YYYY-MM-DD): ")
            total = float(input("Total: "))
            cotizaciones_manager.agregar_cotizacion(fecha, cliente_id, total)
            print("Cotización agregada exitosamente.")

        elif opcion == "2":
            cotizaciones = cotizaciones_manager.listar_cotizaciones()
            for c in cotizaciones:
                print(dict(c))

        elif opcion == "3":
            cotizacion_id = int(input("ID de la cotización a actualizar: "))
            cliente_id = int(input("Nuevo ID del cliente: "))
            fecha = input("Nueva fecha (YYYY-MM-DD): ")
            total = float(input("Nuevo total: "))
            cotizaciones_manager.actualizar_cotizacion(cotizacion_id, fecha, cliente_id, total)
            print("Cotización actualizada exitosamente.")

        elif opcion == "4":
            cotizacion_id = int(input("ID de la cotización a eliminar: "))
            cotizaciones_manager.eliminar_cotizacion(cotizacion_id)
            print("Cotización eliminada exitosamente.")

        elif opcion == "0":
            break

# Menú principal
def menu_principal():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Clientes")
        print("2. Vehículos")
        print("3. Empleados")
        print("4. Servicios")
        print("5. Repuestos")
        print("6. Cotizaciones")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            menu_clientes()
        elif opcion == "2":
            menu_vehiculos()
        elif opcion == "3":
            menu_empleados()
        elif opcion == "4":
            menu_servicios()
        elif opcion == "5":
            menu_repuestos()
        elif opcion == "6":
            menu_cotizaciones()
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente de nuevo.")