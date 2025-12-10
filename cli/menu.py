# tui/menu.py

from managers import clientes_manager

def menu_clientes():
    while True:
        print("\n--- MENU CLIENTES ---")
        print("1. Agregar cliente")
        print("2. Listar clientes")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # Verificar permiso para crear clientes
            if not verificar_permiso('clientes', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear clientes")
                continue  # Regresar al menú de clientes

            try:
                nombre = input("Nombre: ")
                if validaciones_activadas:
                    validador = ValidadorCliente()
                    if not validador.validar_nombre_cliente(nombre):
                        error_result = validador.validar_cliente({'nombre': nombre, 'direccion': ''})
                        print(f"Error en nombre: {error_result['errores'][0]}")
                        continue  # Regresar al menú de clientes

                direccion = input("Dirección: ")
                if validaciones_activadas and direccion and direccion.strip():
                    if not validador.validar_direccion_cliente(direccion):
                        print("Error en dirección: Dirección inválida. Longitud debe estar entre 2 y 200 caracteres")
                        continue  # Regresar al menú de clientes

                telefono = input("Teléfono: ")
                if validaciones_activadas and telefono and telefono.strip():
                    if not validador.validar_telefono_cliente(telefono):
                        print("Error en teléfono: Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")
                        continue  # Regresar al menú de clientes

                if validaciones_activadas:
                    clientes_manager.agregar_cliente_validado_con_telefono(nombre, direccion, telefono)
                    print("Cliente agregado exitosamente con validación.")
                else:
                    clientes_manager.agregar_cliente_con_telefono(nombre, direccion, telefono)
                    print("Cliente agregado exitosamente.")
            except ValueError as e:
                print(f"Error al agregar cliente: {e}")

        elif opcion == "2":
            clientes = clientes_manager.listar_clientes()
            print("\nClientes registrados:")
            for c in clientes:
                print(dict(c))

        elif opcion == "3":
            # Verificar permiso para actualizar clientes
            if not verificar_permiso('clientes', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar clientes")
                continue  # Regresar al menú de clientes

            cliente_id = int(input("ID del cliente a actualizar: "))
            try:
                nombre = input("Nuevo nombre: ")
                if validaciones_activadas:
                    validador = ValidadorCliente()
                    if not validador.validar_nombre_cliente(nombre):
                        error_result = validador.validar_cliente({'nombre': nombre, 'direccion': ''})
                        print(f"Error en nombre: {error_result['errores'][0]}")
                        continue  # Regresar al menú de clientes

                direccion = input("Nueva dirección: ")
                if validaciones_activadas and direccion and direccion.strip():
                    if not validador.validar_direccion_cliente(direccion):
                        print("Error en dirección: Dirección inválida. Longitud debe estar entre 2 y 200 caracteres")
                        continue  # Regresar al menú de clientes

                telefono = input("Nuevo teléfono: ")
                if validaciones_activadas and telefono and telefono.strip():
                    if not validador.validar_telefono_cliente(telefono):
                        print("Error en teléfono: Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")
                        continue  # Regresar al menú de clientes

                if validaciones_activadas:
                    clientes_manager.actualizar_cliente_validado_con_telefono(cliente_id, nombre, direccion, telefono)
                    print("Cliente actualizado exitosamente con validación.")
                else:
                    clientes_manager.actualizar_cliente_con_telefono(cliente_id, nombre, direccion, telefono)
                    print("Cliente actualizado exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar cliente: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar clientes
            if not verificar_permiso('clientes', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar clientes")
                continue  # Regresar al menú de clientes

            cliente_id = int(input("ID del cliente a eliminar: "))
            clientes_manager.eliminar_cliente(cliente_id)
            print("Cliente eliminado exitosamente.")

        elif opcion == "0":
            break

        else:
            print("Opcion invalida. Intente de nuevo.")
            
# Menú vehículos
from managers import vehiculos_manager
from validaciones.validador_vehiculo import ValidadorVehiculo
def menu_vehiculos():
    while True:
        print("\n--- MENU VEHICULOS ---")
        print("1. Agregar vehiculo")
        print("2. Listar vehiculos")
        print("3. Actualizar vehiculo")
        print("4. Eliminar vehiculo")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            # Verificar permiso para crear vehículos
            if not verificar_permiso('vehiculos', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear vehículos")
                continue  # Regresar al menú de vehículos

            # Mostrar clientes existentes
            clientes = clientes_manager.listar_clientes()
            if not clientes:
                print("No hay clientes registrados. Primero agregue un cliente.")
                continue
            print("\nClientes disponibles:")
            for c in clientes:
                print(f"ID: {c['id']}, Nombre: {c['nombre']}")
            cliente_id = int(input("Seleccione ID del cliente propietario: "))

            try:
                placa = input("Placa: ")
                if validaciones_activadas:
                    validador = ValidadorVehiculo()
                    if not validador.validar_placa_vehiculo(placa):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': '', 'modelo': '', 'anio': 0, 'cliente_id': cliente_id})
                        print(f"Error en placa: {error_result['errores'][0]}")
                        continue  # Regresar al menú de vehículos

                marca = input("Marca: ")
                if validaciones_activadas and marca and marca.strip():
                    if not validador.validar_marca_vehiculo(marca):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': '', 'anio': 0, 'cliente_id': cliente_id})
                        print(f"Error en marca: {error_result['errores'][1] if len(error_result['errores']) > 1 else error_result['errores'][0]}")
                        continue  # Regresar al menú de vehículos

                modelo = input("Modelo: ")
                if validaciones_activadas and modelo and modelo.strip():
                    if not validador.validar_modelo_vehiculo(modelo):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': modelo, 'anio': 0, 'cliente_id': cliente_id})
                        print(f"Error en modelo: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Modelo inválido'}")
                        continue  # Regresar al menú de vehículos

                anio = int(input("Año: "))
                if validaciones_activadas:
                    # Validar año inmediatamente
                    if not validador.validar_anio_vehiculo(anio):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': modelo, 'anio': anio, 'cliente_id': cliente_id})
                        print(f"Error en año: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Año inválido'}")
                        continue  # Regresar al menú de vehículos

                if validaciones_activadas:
                    vehiculos_manager.agregar_vehiculo_validado(placa, marca, modelo, anio, cliente_id)
                    print("Vehiculo agregado exitosamente con validación.")
                else:
                    vehiculos_manager.agregar_vehiculo(placa, marca, modelo, anio, cliente_id)
                    print("Vehiculo agregado exitosamente.")
            except ValueError as e:
                print(f"Error al agregar vehículo: {e}")

        elif opcion == "2":
            vehiculos = vehiculos_manager.listar_vehiculos()
            print("\nVehiculos registrados:")
            for v in vehiculos:
                print(dict(v))

        elif opcion == "3":
            # Verificar permiso para actualizar vehículos
            if not verificar_permiso('vehiculos', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar vehículos")
                continue  # Regresar al menú de vehículos

            placa_actual = input("Placa del vehículo a actualizar: ")
            try:
                placa = input("Nueva placa: ")
                if validaciones_activadas:
                    validador = ValidadorVehiculo()
                    if not validador.validar_placa_vehiculo(placa):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': '', 'modelo': '', 'anio': 0, 'cliente_id': 1})
                        print(f"Error en placa: {error_result['errores'][0]}")
                        continue  # Regresar al menú de vehículos

                marca = input("Nueva marca: ")
                if validaciones_activadas and marca and marca.strip():
                    if not validador.validar_marca_vehiculo(marca):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': '', 'anio': 0, 'cliente_id': 1})
                        print(f"Error en marca: {error_result['errores'][1] if len(error_result['errores']) > 1 else error_result['errores'][0]}")
                        continue  # Regresar al menú de vehículos

                modelo = input("Nuevo modelo: ")
                if validaciones_activadas and modelo and modelo.strip():
                    if not validador.validar_modelo_vehiculo(modelo):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': modelo, 'anio': 0, 'cliente_id': 1})
                        print(f"Error en modelo: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Modelo inválido'}")
                        continue  # Regresar al menú de vehículos

                anio = int(input("Nuevo año: "))
                if validaciones_activadas:
                    # Validar año inmediatamente
                    if not validador.validar_anio_vehiculo(anio):
                        error_result = validador.validar_vehiculo({'placa': placa, 'marca': marca, 'modelo': modelo, 'anio': anio, 'cliente_id': 1})
                        print(f"Error en año: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Año inválido'}")
                        continue  # Regresar al menú de vehículos

                # Reasignar cliente si se desea
                clientes = clientes_manager.listar_clientes()
                for c in clientes:
                    print(f"ID: {c['id']}, Nombre: {c['nombre']}")
                cliente_id = int(input("Nuevo ID del cliente propietario: "))

                if validaciones_activadas:
                    vehiculos_manager.actualizar_vehiculo_validado(placa_actual, placa, marca, modelo, anio, cliente_id)
                    print("Vehiculo actualizado exitosamente con validación.")
                else:
                    vehiculos_manager.actualizar_vehiculo(placa_actual, placa, marca, modelo, anio, cliente_id)
                    print("Vehiculo actualizado exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar vehículo: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar vehículos
            if not verificar_permiso('vehiculos', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar vehículos")
                continue  # Regresar al menú de vehículos

            placa = input("Placa del vehículo a eliminar: ")
            vehiculos_manager.eliminar_vehiculo(placa)
            print("Vehiculo eliminado exitosamente.")

        elif opcion == "0":
            break

        else:
            print("Opción invalida. Intente de nuevo.")
            
# Menú empleados
from managers import empleados_manager
from validaciones.validador_empleado import ValidadorEmpleado
def menu_empleados():
    while True:
        print("\n--- MENU EMPLEADOS ---")
        print("1. Agregar empleado")
        print("2. Listar empleados")
        print("3. Actualizar empleado")
        print("4. Eliminar empleado")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            # Verificar permiso para crear empleados
            if not verificar_permiso('empleados', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear empleados")
                continue  # Regresar al menú de empleados

            try:
                nombre = input("Nombre: ")
                if validaciones_activadas:
                    validador = ValidadorEmpleado()
                    if not validador.validar_nombre_empleado(nombre):
                        error_result = validador.validar_empleado({'nombre': nombre, 'especialidad': ''})
                        print(f"Error en nombre: {error_result['errores'][0]}")
                        continue  # Regresar al menú de empleados

                especialidad = input("Especialidad: ")
                if validaciones_activadas and especialidad and especialidad.strip():
                    if not validador.validar_especialidad_empleado(especialidad):
                        print("Error en especialidad: Especialidad inválida. Longitud mínima de 2 caracteres y máxima de 100 caracteres")
                        continue  # Regresar al menú de empleados

                telefono = input("Telefono: ")
                if validaciones_activadas and telefono and telefono.strip():
                    if not validador.validar_telefono_empleado(telefono):
                        print("Error en teléfono: Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")
                        continue  # Regresar al menú de empleados

                if validaciones_activadas:
                    empleados_manager.agregar_empleado_validado_con_telefono(nombre, especialidad, telefono)
                    print("Empleado agregado exitosamente con validación.")
                else:
                    empleados_manager.agregar_empleado_con_telefono(nombre, especialidad, telefono)
                    print("Empleado agregado exitosamente.")
            except ValueError as e:
                print(f"Error al agregar empleado: {e}")

        elif opcion == "2":
            empleados = empleados_manager.listar_empleados()
            for e in empleados:
                print(dict(e))

        elif opcion == "3":
            # Verificar permiso para actualizar empleados
            if not verificar_permiso('empleados', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar empleados")
                continue  # Regresar al menú de empleados

            empleado_id = int(input("ID del empleado a actualizar: "))
            try:
                nombre = input("Nuevo nombre: ")
                if validaciones_activadas:
                    validador = ValidadorEmpleado()
                    if not validador.validar_nombre_empleado(nombre):
                        error_result = validador.validar_empleado({'nombre': nombre, 'especialidad': ''})
                        print(f"Error en nombre: {error_result['errores'][0]}")
                        continue  # Regresar al menú de empleados

                especialidad = input("Nueva especialidad: ")
                if validaciones_activadas and especialidad and especialidad.strip():
                    if not validador.validar_especialidad_empleado(especialidad):
                        print("Error en especialidad: Especialidad inválida. Longitud mínima de 2 caracteres y máxima de 100 caracteres")
                        continue  # Regresar al menú de empleados

                telefono = input("Nuevo telefono: ")
                if validaciones_activadas and telefono and telefono.strip():
                    if not validador.validar_telefono_empleado(telefono):
                        print("Error en teléfono: Teléfono inválido. Debe tener formato de número de Bolivia (celular o fijo)")
                        continue  # Regresar al menú de empleados

                if validaciones_activadas:
                    empleados_manager.actualizar_empleado_validado_con_telefono(empleado_id, nombre, especialidad, telefono)
                    print("Empleado actualizado exitosamente con validación.")
                else:
                    empleados_manager.actualizar_empleado_con_telefono(empleado_id, nombre, especialidad, telefono)
                    print("Empleado actualizado exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar empleado: {e}")

        elif opcion == "4":
            empleado_id = int(input("ID del empleado a eliminar: "))
            empleados_manager.eliminar_empleado(empleado_id)
            print("Empleado eliminado exitosamente.")

        elif opcion == "0":
            break

# Menú servicios
from managers import servicios_manager
from validaciones.validador_servicio import ValidadorServicio
def menu_servicios():
    while True:
        print("\n--- MENU SERVICIOS ---")
        print("1. Agregar servicio")
        print("2. Listar servicios")
        print("3. Actualizar servicio")
        print("4. Eliminar servicio")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            # Verificar permiso para crear servicios
            if not verificar_permiso('servicios', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear servicios")
                continue  # Regresar al menú de servicios

            vehiculos = vehiculos_manager.listar_vehiculos()
            if not vehiculos:
                print("No hay vehiculos. Primero agregue un vehiculo.")
                continue
            print("Vehiculos disponibles:")
            for v in vehiculos:
                print(f"Placa: {v['placa']}, Marca: {v['marca']}, Modelo: {v['modelo']}")
            vehiculo_placa = input("Seleccione placa del vehículo: ")

            empleados = empleados_manager.listar_empleados()
            if not empleados:
                print("No hay empleados. Primero agregue un empleado.")
                continue
            print("Empleados disponibles:")
            for e in empleados:
                print(f"ID: {e['id']}, Nombre: {e['nombre']}")
            empleado_id = int(input("Seleccione ID del empleado: "))

            try:
                descripcion = input("Descripcion: ")
                if validaciones_activadas and descripcion and descripcion.strip():
                    validador = ValidadorServicio()
                    if not validador.validar_descripcion_servicio(descripcion):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': 0, 'fecha': '', 'vehiculo_placa': vehiculo_placa, 'empleado_id': empleado_id})
                        print(f"Error en descripción: {error_result['errores'][0]}")
                        continue  # Regresar al menú de servicios

                costo = float(input("Costo: "))
                if validaciones_activadas:
                    if not validador.validar_costo_servicio(costo):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': costo, 'fecha': '', 'vehiculo_placa': vehiculo_placa, 'empleado_id': empleado_id})
                        print(f"Error en costo: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Costo inválido'}")
                        continue  # Regresar al menú de servicios

                fecha = input("Fecha (YYYY-MM-DD): ")
                if validaciones_activadas and fecha and fecha.strip():
                    if not validador.validar_fecha_servicio(fecha):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': costo, 'fecha': fecha, 'vehiculo_placa': vehiculo_placa, 'empleado_id': empleado_id})
                        print(f"Error en fecha: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Fecha inválida'}")
                        continue  # Regresar al menú de servicios

                if validaciones_activadas:
                    servicios_manager.agregar_servicio_validado(descripcion, costo, fecha, vehiculo_placa, empleado_id)
                    print("Servicio agregado exitosamente con validación.")
                else:
                    servicios_manager.agregar_servicio(descripcion, costo, fecha, vehiculo_placa, empleado_id)
                    print("Servicio agregado exitosamente.")
            except ValueError as e:
                print(f"Error al agregar servicio: {e}")

        elif opcion == "2":
            servicios = servicios_manager.listar_servicios()
            for s in servicios:
                print(dict(s))

        elif opcion == "3":
            # Verificar permiso para actualizar servicios
            if not verificar_permiso('servicios', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar servicios")
                continue  # Regresar al menú de servicios

            servicio_id = int(input("ID del servicio a actualizar: "))
            try:
                descripcion = input("Nueva descripción: ")
                if validaciones_activadas and descripcion and descripcion.strip():
                    validador = ValidadorServicio()
                    if not validador.validar_descripcion_servicio(descripcion):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': 0, 'fecha': '', 'vehiculo_placa': '', 'empleado_id': 1})
                        print(f"Error en descripción: {error_result['errores'][0]}")
                        continue  # Regresar al menú de servicios

                costo = float(input("Nuevo costo: "))
                if validaciones_activadas:
                    if not validador.validar_costo_servicio(costo):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': costo, 'fecha': '', 'vehiculo_placa': '', 'empleado_id': 1})
                        print(f"Error en costo: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Costo inválido'}")
                        continue  # Regresar al menú de servicios

                fecha = input("Nueva fecha (YYYY-MM-DD): ")
                if validaciones_activadas and fecha and fecha.strip():
                    if not validador.validar_fecha_servicio(fecha):
                        error_result = validador.validar_servicio({'descripcion': descripcion, 'costo': costo, 'fecha': fecha, 'vehiculo_placa': '', 'empleado_id': 1})
                        print(f"Error en fecha: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Fecha inválida'}")
                        continue  # Regresar al menú de servicios

                # Seleccionar vehículo y empleado de nuevo
                vehiculos = vehiculos_manager.listar_vehiculos()
                for v in vehiculos:
                    print(f"Placa: {v['placa']}, Marca: {v['marca']}, Modelo: {v['modelo']}")
                vehiculo_placa = input("Placa del vehículo: ")
                empleado_id = int(input("ID del empleado: "))

                if validaciones_activadas:
                    servicios_manager.actualizar_servicio_validado(servicio_id, descripcion, costo, fecha, vehiculo_placa, empleado_id)
                    print("Servicio actualizado exitosamente con validación.")
                else:
                    servicios_manager.actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_placa, empleado_id)
                    print("Servicio actualizado exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar servicio: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar servicios
            if not verificar_permiso('servicios', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar servicios")
                continue  # Regresar al menú de servicios

            servicio_id = int(input("ID del servicio a eliminar: "))
            servicios_manager.eliminar_servicio(servicio_id)
            print("Servicio eliminado exitosamente.")

        elif opcion == "0":
            break

# Menu repuestos
from managers import repuestos_manager
from validaciones.validador_repuesto import ValidadorRepuesto
def menu_repuestos():
    while True:
        print("\n--- MENU REPUESTOS ---")
        print("1. Agregar repuesto")
        print("2. Listar repuestos")
        print("3. Actualizar repuesto")
        print("4. Eliminar repuesto")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # Verificar permiso para crear repuestos
            if not verificar_permiso('repuestos', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear repuestos")
                continue  # Regresar al menú de repuestos

            try:
                codigo = input("Codigo: ")
                if validaciones_activadas and codigo and codigo.strip():
                    validador = ValidadorRepuesto()
                    if not validador.validar_codigo_repuesto(codigo):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': '', 'precio': 0, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en código: {error_result['errores'][0]}")
                        continue  # Regresar al menú de repuestos

                nombre = input("Nombre: ")
                if validaciones_activadas and nombre and nombre.strip():
                    if not validador.validar_nombre_repuesto(nombre):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': 0, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en nombre: {error_result['errores'][1] if len(error_result['errores']) > 1 else error_result['errores'][0]}")
                        continue  # Regresar al menú de repuestos

                precio = float(input("Precio: "))
                if validaciones_activadas:
                    if not validador.validar_precio_repuesto(precio):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en precio: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Precio inválido'}")
                        continue  # Regresar al menú de repuestos

                cantidad = int(input("Cantidad: "))
                if validaciones_activadas:
                    if not validador.validar_cantidad_repuesto(cantidad):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'proveedor': ''})
                        print(f"Error en cantidad: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Cantidad inválida'}")
                        continue  # Regresar al menú de repuestos

                proveedor = input("Proveedor: ")
                if validaciones_activadas and proveedor and proveedor.strip():
                    if not validador.validar_proveedor_repuesto(proveedor):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'proveedor': proveedor})
                        print(f"Error en proveedor: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Proveedor inválido'}")
                        continue  # Regresar al menú de repuestos

                if validaciones_activadas:
                    repuestos_manager.agregar_repuesto_validado(codigo, nombre, precio, cantidad, proveedor)
                    print("Repuesto agregado exitosamente con validación.")
                else:
                    repuestos_manager.agregar_repuesto(codigo, nombre, precio, cantidad, proveedor)
                    print("Repuesto agregado exitosamente.")
            except ValueError as e:
                print(f"Error al agregar repuesto: {e}")

        elif opcion == "2":
            repuestos = repuestos_manager.listar_repuestos()
            for r in repuestos:
                print(dict(r))

        elif opcion == "3":
            # Verificar permiso para actualizar repuestos
            if not verificar_permiso('repuestos', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar repuestos")
                continue  # Regresar al menú de repuestos

            repuesto_id = int(input("ID del repuesto a actualizar: "))
            try:
                codigo = input("Nuevo código: ")
                if validaciones_activadas and codigo and codigo.strip():
                    validador = ValidadorRepuesto()
                    if not validador.validar_codigo_repuesto(codigo):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': '', 'precio': 0, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en código: {error_result['errores'][0]}")
                        continue  # Regresar al menú de repuestos

                nombre = input("Nuevo nombre: ")
                if validaciones_activadas and nombre and nombre.strip():
                    if not validador.validar_nombre_repuesto(nombre):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': 0, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en nombre: {error_result['errores'][1] if len(error_result['errores']) > 1 else error_result['errores'][0]}")
                        continue  # Regresar al menú de repuestos

                precio = float(input("Nuevo precio: "))
                if validaciones_activadas:
                    if not validador.validar_precio_repuesto(precio):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': 0, 'proveedor': ''})
                        print(f"Error en precio: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Precio inválido'}")
                        continue  # Regresar al menú de repuestos

                cantidad = int(input("Nueva cantidad: "))
                if validaciones_activadas:
                    if not validador.validar_cantidad_repuesto(cantidad):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'proveedor': ''})
                        print(f"Error en cantidad: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Cantidad inválida'}")
                        continue  # Regresar al menú de repuestos

                proveedor = input("Nuevo proveedor: ")
                if validaciones_activadas and proveedor and proveedor.strip():
                    if not validador.validar_proveedor_repuesto(proveedor):
                        error_result = validador.validar_repuesto({'codigo': codigo, 'nombre': nombre, 'precio': precio, 'cantidad': cantidad, 'proveedor': proveedor})
                        print(f"Error en proveedor: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Proveedor inválido'}")
                        continue  # Regresar al menú de repuestos

                if validaciones_activadas:
                    repuestos_manager.actualizar_repuesto_validado(repuesto_id, codigo, nombre, precio, cantidad, proveedor)
                    print("Repuesto actualizado exitosamente con validación.")
                else:
                    repuestos_manager.actualizar_repuesto(repuesto_id, codigo, nombre, precio, cantidad, proveedor)
                    print("Repuesto actualizado exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar repuesto: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar repuestos
            if not verificar_permiso('repuestos', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar repuestos")
                continue  # Regresar al menú de repuestos

            repuesto_id = int(input("ID del repuesto a eliminar: "))
            repuestos_manager.eliminar_repuesto(repuesto_id)
            print("Repuesto eliminado exitosamente.")

        elif opcion == "0":
            break

# Menú usuarios
from managers import usuarios_manager
from validaciones.validador_base import ValidadorBase
def menu_usuarios():
    while True:
        print("\n--- MENU USUARIOS ---")
        print("1. Agregar usuario")
        print("2. Listar usuarios")
        print("3. Actualizar usuario")
        print("4. Eliminar usuario")
        print("5. Buscar usuarios por rol")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # Verificar permiso para crear usuarios
            if not verificar_permiso('usuarios', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear usuarios")
                continue  # Regresar al menú de usuarios

            try:
                nombre = input("Nombre: ")
                if validaciones_activadas:
                    validador = ValidadorBase()
                    if not validador.validar_nombre_bolivia(nombre):
                        print("Error en nombre: Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")
                        continue  # Regresar al menú de usuarios

                email = input("Email: ")
                if validaciones_activadas:
                    if not validador.validar_formato_email(email):
                        print("Error en email: Email inválido. Formato incorrecto")
                        continue  # Regresar al menú de usuarios

                print("Roles disponibles: ADMINISTRADOR, USUARIO, INVITADO")
                rol = input("Rol: ").upper()
                if validaciones_activadas:
                    if rol not in ['ADMINISTRADOR', 'USUARIO', 'INVITADO']:
                        print("Error en rol: Rol inválido. Debe ser uno de: ADMINISTRADOR, USUARIO, INVITADO")
                        continue  # Regresar al menú de usuarios

                password_hash = input("Password hash: ")
                if validaciones_activadas:
                    if not validador.validar_no_vacio(password_hash):
                        print("Error en password hash: No puede estar vacío")
                        continue  # Regresar al menú de usuarios

                if validaciones_activadas:
                    user_id = usuarios_manager.crear_usuario_validado(nombre, email, rol, password_hash)
                    print(f"Usuario agregado exitosamente con ID: {user_id} con validación.")
                else:
                    user_id = usuarios_manager.crear_usuario(nombre, email, rol, password_hash)
                    print(f"Usuario agregado exitosamente con ID: {user_id}.")
            except ValueError as e:
                print(f"Error al agregar usuario: {e}")

        elif opcion == "2":
            usuarios = usuarios_manager.listar_usuarios()
            print("\nUsuarios registrados:")
            for u in usuarios:
                print(dict(u))

        elif opcion == "3":
            # Verificar permiso para actualizar usuarios
            if not verificar_permiso('usuarios', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar usuarios")
                continue  # Regresar al menú de usuarios

            user_id = int(input("ID del usuario a actualizar: "))
            try:
                nombre = input("Nuevo nombre: ")
                if validaciones_activadas:
                    validador = ValidadorBase()
                    if not validador.validar_nombre_bolivia(nombre):
                        print("Error en nombre: Nombre inválido. Debe contener solo caracteres alfabéticos, espacios, apóstrofes y puntos, sin números ni caracteres especiales")
                        continue  # Regresar al menú de usuarios

                email = input("Nuevo email: ")
                if validaciones_activadas:
                    if not validador.validar_formato_email(email):
                        print("Error en email: Email inválido. Formato incorrecto")
                        continue  # Regresar al menú de usuarios

                print("Roles disponibles: ADMINISTRADOR, USUARIO, INVITADO")
                rol = input("Nuevo rol: ").upper()
                if validaciones_activadas:
                    if rol not in ['ADMINISTRADOR', 'USUARIO', 'INVITADO']:
                        print("Error en rol: Rol inválido. Debe ser uno de: ADMINISTRADOR, USUARIO, INVITADO")
                        continue  # Regresar al menú de usuarios

                password_hash = input("Nuevo password hash: ")
                if validaciones_activadas:
                    if not validador.validar_no_vacio(password_hash):
                        print("Error en password hash: No puede estar vacío")
                        continue  # Regresar al menú de usuarios

                if validaciones_activadas:
                    # Usamos el método que no aplica validación adicional al actualizar
                    affected_rows = usuarios_manager.actualizar_usuario(user_id, nombre, email, rol, password_hash)
                    print(f"Usuario actualizado exitosamente. Filas afectadas: {affected_rows} con validación.")
                else:
                    affected_rows = usuarios_manager.actualizar_usuario(user_id, nombre, email, rol, password_hash)
                    print(f"Usuario actualizado exitosamente. Filas afectadas: {affected_rows}.")
            except ValueError as e:
                print(f"Error al actualizar usuario: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar usuarios
            if not verificar_permiso('usuarios', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar usuarios")
                continue  # Regresar al menú de usuarios

            user_id = int(input("ID del usuario a eliminar: "))
            usuarios_manager.eliminar_usuario(user_id)
            print("Usuario eliminado exitosamente.")

        elif opcion == "5":
            print("Roles disponibles: ADMINISTRADOR, USUARIO, INVITADO")
            rol = input("Introduzca el rol a buscar: ").upper()
            if rol in ['ADMINISTRADOR', 'USUARIO', 'INVITADO']:
                usuarios = usuarios_manager.obtener_usuarios_por_rol(rol)
                print(f"\nUsuarios con rol {rol}:")
                for u in usuarios:
                    print(dict(u))
            else:
                print("Rol inválido. Debe ser uno de: ADMINISTRADOR, USUARIO, INVITADO")

        elif opcion == "0":
            break

        else:
            print("Opción inválida. Intente de nuevo.")

# Menú cotizaciones
from managers import cotizaciones_manager
from validaciones.validador_cotizacion import ValidadorCotizacion
def menu_cotizaciones():
    while True:
        print("\n--- MENU COTIZACIONES ---")
        print("1. Agregar cotizacion")
        print("2. Listar cotizaciones")
        print("3. Actualizar cotizacion")
        print("4. Eliminar cotizacion")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            # Verificar permiso para crear cotizaciones
            if not verificar_permiso('cotizaciones', 'create'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para crear cotizaciones")
                continue  # Regresar al menú de cotizaciones

            clientes = clientes_manager.listar_clientes()
            if not clientes:
                print("No hay clientes. Primero agregue un cliente.")
                continue
            print("Clientes disponibles:")
            for c in clientes:
                print(f"ID: {c['id']}, Nombre: {c['nombre']}")
            cliente_id = int(input("Seleccione ID del cliente: "))

            try:
                fecha = input("Fecha (YYYY-MM-DD): ")
                if validaciones_activadas and fecha and fecha.strip():
                    validador = ValidadorCotizacion()
                    if not validador.validar_fecha_cotizacion(fecha):
                        error_result = validador.validar_cotizacion({'fecha': fecha, 'cliente_id': cliente_id, 'total': 0})
                        print(f"Error en fecha: {error_result['errores'][0]}")
                        continue  # Regresar al menú de cotizaciones

                total = float(input("Total: "))
                if validaciones_activadas:
                    if not validador.validar_total_cotizacion(total):
                        error_result = validador.validar_cotizacion({'fecha': fecha, 'cliente_id': cliente_id, 'total': total})
                        print(f"Error en total: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Total inválido'}")
                        continue  # Regresar al menú de cotizaciones

                if validaciones_activadas:
                    cotizaciones_manager.agregar_cotizacion_validada(fecha, cliente_id, total)
                    print("Cotización agregada exitosamente con validación.")
                else:
                    cotizaciones_manager.agregar_cotizacion(fecha, cliente_id, total)
                    print("Cotización agregada exitosamente.")
            except ValueError as e:
                print(f"Error al agregar cotización: {e}")

        elif opcion == "2":
            cotizaciones = cotizaciones_manager.listar_cotizaciones()
            for c in cotizaciones:
                print(dict(c))

        elif opcion == "3":
            # Verificar permiso para actualizar cotizaciones
            if not verificar_permiso('cotizaciones', 'update'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para actualizar cotizaciones")
                continue  # Regresar al menú de cotizaciones

            cotizacion_id = int(input("ID de la cotizacion a actualizar: "))
            cliente_id = int(input("Nuevo ID del cliente: "))

            try:
                fecha = input("Nueva fecha (YYYY-MM-DD): ")
                if validaciones_activadas and fecha and fecha.strip():
                    validador = ValidadorCotizacion()
                    if not validador.validar_fecha_cotizacion(fecha):
                        error_result = validador.validar_cotizacion({'fecha': fecha, 'cliente_id': cliente_id, 'total': 0})
                        print(f"Error en fecha: {error_result['errores'][0]}")
                        continue  # Regresar al menú de cotizaciones

                total = float(input("Nuevo total: "))
                if validaciones_activadas:
                    if not validador.validar_total_cotizacion(total):
                        error_result = validador.validar_cotizacion({'fecha': fecha, 'cliente_id': cliente_id, 'total': total})
                        print(f"Error en total: {error_result['errores'][-1] if len(error_result['errores']) > 0 else 'Total inválido'}")
                        continue  # Regresar al menú de cotizaciones

                if validaciones_activadas:
                    cotizaciones_manager.actualizar_cotizacion_validada(cotizacion_id, fecha, cliente_id, total)
                    print("Cotización actualizada exitosamente con validación.")
                else:
                    cotizaciones_manager.actualizar_cotizacion(cotizacion_id, fecha, cliente_id, total)
                    print("Cotización actualizada exitosamente.")
            except ValueError as e:
                print(f"Error al actualizar cotización: {e}")

        elif opcion == "4":
            # Verificar permiso para eliminar cotizaciones
            if not verificar_permiso('cotizaciones', 'delete'):
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para eliminar cotizaciones")
                continue  # Regresar al menú de cotizaciones

            cotizacion_id = int(input("ID de la cotizacion a eliminar: "))
            cotizaciones_manager.eliminar_cotizacion(cotizacion_id)
            print("Cotizacion eliminada exitosamente.")

        elif opcion == "0":
            break

# Variable global para controlar el usuario actual y si las validaciones están activadas
current_user_role = 'INVITADO'  # Rol por defecto
validaciones_activadas = False

def verificar_permiso(modulo, accion):
    """Función auxiliar para verificar permisos de usuario"""
    from utils.access_control import AccessControl
    return AccessControl.verificar_acceso(current_user_role, modulo, accion)

def set_user_role():
    """Función para establecer el rol del usuario actual"""
    global current_user_role
    print(f"\nROL ACTUAL: {current_user_role}")
    print("Para cambiar rol temporalmente (solo para pruebas):")
    print("1. ADMINISTRADOR")
    print("2. USUARIO")
    print("3. INVITADO")
    print("4. Mantener actual")

    opcion = input("Seleccione el rol: ")
    roles = {"1": "ADMINISTRADOR", "2": "USUARIO", "3": "INVITADO"}

    if opcion in roles:
        current_user_role = roles[opcion]
        print(f"Rol cambiado a: {current_user_role}")
    elif opcion != "4":
        print("Opción inválida. Manteniendo rol actual.")

def menu_validaciones():
    """Menú para activar/desactivar las validaciones"""
    global validaciones_activadas
    while True:
        print("\n--- MENU VALIDACIONES ---")
        print(f"Estado actual de validaciones: {'ACTIVADAS' if validaciones_activadas else 'DESACTIVADAS'}")
        print("1. Activar validaciones")
        print("2. Desactivar validaciones")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            validaciones_activadas = True
            print("Validaciones activadas. Se verificarán los datos antes de insertarlos en la base de datos.")
        elif opcion == "2":
            validaciones_activadas = False
            print("Validaciones desactivadas. Los datos se insertarán sin verificación.")
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente de nuevo.")

def menu_perfil():
    """Menú para ver y cambiar el perfil de usuario"""
    global current_user_role
    while True:
        print(f"\n--- PERFIL DE USUARIO ---")
        print(f"Rol actual: {current_user_role}")
        print("1. Cambiar rol (solo para pruebas)")
        print("2. Ver permisos del rol")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            set_user_role()
        elif opcion == "2":
            from utils.access_control import AccessControl
            permisos = AccessControl.get_permisos_usuario(current_user_role)
            print(f"\nPermisos para el rol {current_user_role}:")
            for modulo, acciones in permisos.items():
                if acciones:  # Solo mostrar módulos con permisos
                    print(f"  {modulo}: {', '.join(acciones)}")
                else:
                    print(f"  {modulo}: sin permisos")
        elif opcion == "0":
            break
        else:
            print("Opción inválida. Intente de nuevo.")

# Menú principal
def menu_principal():
    global current_user_role

    # Si no hay un rol ya establecido desde la autenticación, solicitar uno temporal
    if current_user_role == 'INVITADO':
        print("Sistema de Gestión de Taller Mecánico - Control de Acceso por Roles")
        print("Para propósitos de prueba, puede cambiar el rol en el menú de Perfil")
        set_user_role()  # Establecer rol inicial solo si es INVITADO

    while True:
        print(f"\n=== MENU PRINCIPAL === [ROL ACTUAL: {current_user_role}]")
        print("1. Clientes")
        print("2. Vehiculos")
        print("3. Empleados")
        print("4. Servicios")
        print("5. Repuestos")
        print("6. Cotizaciones")
        print("7. Usuarios")
        print("8. Perfil")
        print("9. Validaciones")
        print("0. Salir")

        opcion = input("Seleccione una opcion: ")

        # Validar permisos para cada opción del menú
        from utils.access_control import AccessControl

        if opcion == "1":
            # Clientes
            if AccessControl.verificar_acceso(current_user_role, 'clientes', 'read'):
                menu_clientes()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Clientes")
        elif opcion == "2":
            # Vehiculos
            if AccessControl.verificar_acceso(current_user_role, 'vehiculos', 'read'):
                menu_vehiculos()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Vehiculos")
        elif opcion == "3":
            # Empleados
            if AccessControl.verificar_acceso(current_user_role, 'empleados', 'read'):
                menu_empleados()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Empleados")
        elif opcion == "4":
            # Servicios
            if AccessControl.verificar_acceso(current_user_role, 'servicios', 'read'):
                menu_servicios()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Servicios")
        elif opcion == "5":
            # Repuestos
            if AccessControl.verificar_acceso(current_user_role, 'repuestos', 'read'):
                menu_repuestos()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Repuestos")
        elif opcion == "6":
            # Cotizaciones
            if AccessControl.verificar_acceso(current_user_role, 'cotizaciones', 'read'):
                menu_cotizaciones()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Cotizaciones")
        elif opcion == "7":
            # Usuarios (solo ADMINISTRADOR)
            if AccessControl.verificar_acceso(current_user_role, 'usuarios', 'read'):
                menu_usuarios()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Usuarios")
        elif opcion == "8":
            # Perfil
            menu_perfil()
        elif opcion == "9":
            # Validaciones
            if AccessControl.verificar_acceso(current_user_role, 'administracion', 'access'):
                menu_validaciones()
            else:
                print(f"Acceso denegado: El rol '{current_user_role}' no tiene permiso para acceder a Validaciones")
        elif opcion == "0":
            break
        else:
            print("Opción invalida. Intente de nuevo.")