# cli/menu.py

from managers import clientes_manager, vehiculos_manager, empleados_manager
from managers import servicios_manager, repuestos_manager, cotizaciones_manager
from managers import usuarios_manager
from utils.backup import crear_backup, listar_backups
from utils.logs import registrar_operacion, registrar_acceso, registrar_error
import getpass

# Variable global para almacenar el usuario autenticado
usuario_actual = None

def iniciar_sesion():
    global usuario_actual
    print("\n=== INICIAR SESIÓN ===")
    username = input("Nombre de usuario: ")
    password = getpass.getpass("Contraseña: ")  # Oculta la contraseña al escribir

    usuario = usuarios_manager.autenticar_usuario(username, password)

    if usuario:
        usuario_actual = usuario
        print(f"Bienvenido, {usuario['nombre_completo'] or usuario['username']}!")
        registrar_acceso(usuario['username'], "EXITOSO", "Inicio de sesión")
        return True
    else:
        print("Credenciales inválidas.")
        registrar_acceso(username, "FALLIDO", "Intento de inicio de sesión fallido")
        return False

def menu_clientes():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU CLIENTES ---")
        print("1. Agregar cliente")
        print("2. Listar clientes")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                nombre = input("Nombre: ")
                direccion = input("Dirección: ")
                telefono = input("Teléfono: ")
                clientes_manager.agregar_cliente(nombre, direccion, telefono)
                print("Cliente agregado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Agregar Cliente", f"Cliente: {nombre}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Cliente", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar cliente: {e}")
                registrar_error(e, "Agregar Cliente", usuario_actual['username'])

        elif opcion == "2":
            try:
                clientes = clientes_manager.listar_clientes()
                print("\nClientes registrados:")
                for c in clientes:
                    print(dict(c))
            except Exception as e:
                print(f"Error al listar clientes: {e}")
                registrar_error(e, "Listar Clientes", usuario_actual['username'])

        elif opcion == "3":
            try:
                cliente_id = int(input("ID del cliente a actualizar: "))
                nombre = input("Nuevo nombre: ")
                direccion = input("Nueva dirección: ")
                telefono = input("Nuevo teléfono: ")
                clientes_manager.actualizar_cliente(cliente_id, nombre, direccion, telefono)
                print("Cliente actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Cliente", f"Cliente ID: {cliente_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Cliente", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar cliente: {e}")
                registrar_error(e, "Actualizar Cliente", usuario_actual['username'])

        elif opcion == "4":
            try:
                cliente_id = int(input("ID del cliente a eliminar: "))
                clientes_manager.eliminar_cliente(cliente_id)
                print("Cliente eliminado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Cliente", f"Cliente ID: {cliente_id}")
            except Exception as e:
                print(f"Error al eliminar cliente: {e}")
                registrar_error(e, "Eliminar Cliente", usuario_actual['username'])

        elif opcion == "0":
            break

        else:
            print("Opcion invalida. Intente de nuevo.")

# Menú vehículos
def menu_vehiculos():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU VEHICULOS ---")
        print("1. Agregar vehiculo")
        print("2. Listar vehiculos")
        print("3. Actualizar vehiculo")
        print("4. Eliminar vehiculo")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            try:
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
                print("Vehiculo agregado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Agregar Vehículo", f"Vehículo: {placa}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Vehículo", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar vehículo: {e}")
                registrar_error(e, "Agregar Vehículo", usuario_actual['username'])

        elif opcion == "2":
            try:
                vehiculos = vehiculos_manager.listar_vehiculos()
                print("\nVehiculos registrados:")
                for v in vehiculos:
                    print(dict(v))
            except Exception as e:
                print(f"Error al listar vehículos: {e}")
                registrar_error(e, "Listar Vehículos", usuario_actual['username'])

        elif opcion == "3":
            try:
                vehiculo_id = int(input("ID del vehiculo a actualizar: "))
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
                print("Vehiculo actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Vehículo", f"Vehículo ID: {vehiculo_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Vehículo", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar vehículo: {e}")
                registrar_error(e, "Actualizar Vehículo", usuario_actual['username'])

        elif opcion == "4":
            try:
                vehiculo_id = int(input("ID del vehiculo a eliminar: "))
                vehiculos_manager.eliminar_vehiculo(vehiculo_id)
                print("Vehiculo eliminado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Vehículo", f"Vehículo ID: {vehiculo_id}")
            except Exception as e:
                print(f"Error al eliminar vehículo: {e}")
                registrar_error(e, "Eliminar Vehículo", usuario_actual['username'])

        elif opcion == "0":
            break

        else:
            print("Opción invalida. Intente de nuevo.")

# Menú empleados
def menu_empleados():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU EMPLEADOS ---")
        print("1. Agregar empleado")
        print("2. Listar empleados")
        print("3. Actualizar empleado")
        print("4. Eliminar empleado")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            try:
                nombre = input("Nombre: ")
                especialidad = input("Especialidad: ")
                telefono = input("Telefono: ")
                empleados_manager.agregar_empleado(nombre, especialidad, telefono)
                print("Empleado agregado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Agregar Empleado", f"Empleado: {nombre}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Empleado", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar empleado: {e}")
                registrar_error(e, "Agregar Empleado", usuario_actual['username'])

        elif opcion == "2":
            try:
                empleados = empleados_manager.listar_empleados()
                for e in empleados:
                    print(dict(e))
            except Exception as e:
                print(f"Error al listar empleados: {e}")
                registrar_error(e, "Listar Empleados", usuario_actual['username'])

        elif opcion == "3":
            try:
                empleado_id = int(input("ID del empleado a actualizar: "))
                nombre = input("Nuevo nombre: ")
                especialidad = input("Nueva especialidad: ")
                telefono = input("Nuevo telefono: ")
                empleados_manager.actualizar_empleado(empleado_id, nombre, especialidad, telefono)
                print("Empleado actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Empleado", f"Empleado ID: {empleado_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Empleado", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar empleado: {e}")
                registrar_error(e, "Actualizar Empleado", usuario_actual['username'])

        elif opcion == "4":
            try:
                empleado_id = int(input("ID del empleado a eliminar: "))
                empleados_manager.eliminar_empleado(empleado_id)
                print("Empleado eliminado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Empleado", f"Empleado ID: {empleado_id}")
            except Exception as e:
                print(f"Error al eliminar empleado: {e}")
                registrar_error(e, "Eliminar Empleado", usuario_actual['username'])

        elif opcion == "0":
            break

# Menú servicios
def menu_servicios():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU SERVICIOS ---")
        print("1. Agregar servicio")
        print("2. Listar servicios")
        print("3. Actualizar servicio")
        print("4. Eliminar servicio")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            try:
                vehiculos = vehiculos_manager.listar_vehiculos()
                if not vehiculos:
                    print("No hay vehiculos. Primero agregue un vehiculo.")
                    continue
                print("Vehiculos disponibles:")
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

                descripcion = input("Descripcion: ")
                costo = float(input("Costo: "))
                fecha = input("Fecha (YYYY-MM-DD): ")
                servicios_manager.agregar_servicio(descripcion, costo, fecha, vehiculo_id, empleado_id)
                print("Servicio agregado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Agregar Servicio", f"Servicio: {descripcion}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Servicio", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar servicio: {e}")
                registrar_error(e, "Agregar Servicio", usuario_actual['username'])

        elif opcion == "2":
            try:
                servicios = servicios_manager.listar_servicios()
                for s in servicios:
                    print(dict(s))
            except Exception as e:
                print(f"Error al listar servicios: {e}")
                registrar_error(e, "Listar Servicios", usuario_actual['username'])

        elif opcion == "3":
            try:
                servicio_id = int(input("ID del servicio a actualizar: "))
                descripcion = input("Nueva descripción: ")
                costo = float(input("Nuevo costo: "))
                fecha = input("Nueva fecha (YYYY-MM-DD): ")
                # Seleccionar vehículo y empleado de nuevo
                vehiculo_id = int(input("ID del vehiculo: "))
                empleado_id = int(input("ID del empleado: "))
                servicios_manager.actualizar_servicio(servicio_id, descripcion, costo, fecha, vehiculo_id, empleado_id)
                print("Servicio actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Servicio", f"Servicio ID: {servicio_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Servicio", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar servicio: {e}")
                registrar_error(e, "Actualizar Servicio", usuario_actual['username'])

        elif opcion == "4":
            try:
                servicio_id = int(input("ID del servicio a eliminar: "))
                servicios_manager.eliminar_servicio(servicio_id)
                print("Servicio eliminado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Servicio", f"Servicio ID: {servicio_id}")
            except Exception as e:
                print(f"Error al eliminar servicio: {e}")
                registrar_error(e, "Eliminar Servicio", usuario_actual['username'])

        elif opcion == "0":
            break

# Menu repuestos
def menu_repuestos():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU REPUESTOS ---")
        print("1. Agregar repuesto")
        print("2. Listar repuestos")
        print("3. Actualizar repuesto")
        print("4. Eliminar repuesto")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                codigo = input("Codigo: ")
                nombre = input("Nombre: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))
                proveedor = input("Proveedor: ")
                repuestos_manager.agregar_repuesto(codigo, nombre, precio, cantidad, proveedor)
                print("Repuesto agregado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Agregar Repuesto", f"Repuesto: {nombre}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Repuesto", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar repuesto: {e}")
                registrar_error(e, "Agregar Repuesto", usuario_actual['username'])

        elif opcion == "2":
            try:
                repuestos = repuestos_manager.listar_repuestos()
                for r in repuestos:
                    print(dict(r))
            except Exception as e:
                print(f"Error al listar repuestos: {e}")
                registrar_error(e, "Listar Repuestos", usuario_actual['username'])

        elif opcion == "3":
            try:
                repuesto_id = int(input("ID del repuesto a actualizar: "))
                codigo = input("Nuevo código: ")
                nombre = input("Nuevo nombre: ")
                precio = float(input("Nuevo precio: "))
                cantidad = int(input("Nueva cantidad: "))
                proveedor = input("Nuevo proveedor: ")
                repuestos_manager.actualizar_repuesto(repuesto_id, codigo, nombre, precio, cantidad, proveedor)
                print("Repuesto actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Repuesto", f"Repuesto ID: {repuesto_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Repuesto", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar repuesto: {e}")
                registrar_error(e, "Actualizar Repuesto", usuario_actual['username'])

        elif opcion == "4":
            try:
                repuesto_id = int(input("ID del repuesto a eliminar: "))
                repuestos_manager.eliminar_repuesto(repuesto_id)
                print("Repuesto eliminado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Repuesto", f"Repuesto ID: {repuesto_id}")
            except Exception as e:
                print(f"Error al eliminar repuesto: {e}")
                registrar_error(e, "Eliminar Repuesto", usuario_actual['username'])

        elif opcion == "0":
            break

# Menú cotizaciones
def menu_cotizaciones():
    global usuario_actual
    # Verificar permisos
    if not usuarios_manager.verificar_permiso(usuario_actual, 'escritura'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU COTIZACIONES ---")
        print("1. Agregar cotizacion")
        print("2. Listar cotizaciones")
        print("3. Actualizar cotizacion")
        print("4. Eliminar cotizacion")
        print("0. Volver al menú principal")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            try:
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
                registrar_operacion(usuario_actual['username'], "Agregar Cotización", f"Cotización Total: {total}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Agregar Cotización", usuario_actual['username'])
            except Exception as e:
                print(f"Error al agregar cotización: {e}")
                registrar_error(e, "Agregar Cotización", usuario_actual['username'])

        elif opcion == "2":
            try:
                cotizaciones = cotizaciones_manager.listar_cotizaciones()
                for c in cotizaciones:
                    print(dict(c))
            except Exception as e:
                print(f"Error al listar cotizaciones: {e}")
                registrar_error(e, "Listar Cotizaciones", usuario_actual['username'])

        elif opcion == "3":
            try:
                cotizacion_id = int(input("ID de la cotizacion a actualizar: "))
                cliente_id = int(input("Nuevo ID del cliente: "))
                fecha = input("Nueva fecha (YYYY-MM-DD): ")
                total = float(input("Nuevo total: "))
                cotizaciones_manager.actualizar_cotizacion(cotizacion_id, fecha, cliente_id, total)
                print("Cotizacion actualizada exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Cotización", f"Cotización ID: {cotizacion_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Cotización", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar cotización: {e}")
                registrar_error(e, "Actualizar Cotización", usuario_actual['username'])

        elif opcion == "4":
            try:
                cotizacion_id = int(input("ID de la cotizacion a eliminar: "))
                cotizaciones_manager.eliminar_cotizacion(cotizacion_id)
                print("Cotizacion eliminada exitosamente.")
                registrar_operacion(usuario_actual['username'], "Eliminar Cotización", f"Cotización ID: {cotizacion_id}")
            except Exception as e:
                print(f"Error al eliminar cotización: {e}")
                registrar_error(e, "Eliminar Cotización", usuario_actual['username'])

        elif opcion == "0":
            break

# Menú de administración de usuarios
def menu_usuarios():
    global usuario_actual
    # Solo administradores pueden acceder
    if not usuarios_manager.verificar_permiso(usuario_actual, 'admin'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU USUARIOS ---")
        print("1. Crear usuario")
        print("2. Listar usuarios")
        print("3. Actualizar usuario")
        print("4. Eliminar usuario")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                username = input("Nombre de usuario: ")
                password = getpass.getpass("Contraseña: ")
                nombre_completo = input("Nombre completo: ")
                rol = input("Rol (usuario/supervisor/administrador) [usuario]: ") or "usuario"

                usuarios_manager.crear_usuario(username, password, nombre_completo, rol)
                print("Usuario creado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Crear Usuario", f"Usuario: {username}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Crear Usuario", usuario_actual['username'])
            except Exception as e:
                print(f"Error al crear usuario: {e}")
                registrar_error(e, "Crear Usuario", usuario_actual['username'])

        elif opcion == "2":
            try:
                usuarios = usuarios_manager.listar_usuarios()
                print("\nUsuarios registrados:")
                for u in usuarios:
                    print(f"ID: {u['id']}, Usuario: {u['username']}, Rol: {u['rol']}, Activo: {bool(u['activo'])}")
            except Exception as e:
                print(f"Error al listar usuarios: {e}")
                registrar_error(e, "Listar Usuarios", usuario_actual['username'])

        elif opcion == "3":
            try:
                usuario_id = int(input("ID del usuario a actualizar: "))
                username = input("Nuevo nombre de usuario (dejar vacío para no cambiar): ") or None
                password = input("Nueva contraseña (dejar vacío para no cambiar): ") or None
                nombre_completo = input("Nuevo nombre completo (dejar vacío para no cambiar): ") or None
                rol = input("Nuevo rol (dejar vacío para no cambiar): ") or None
                activo_input = input("Estado activo (1=activo, 0=inactivo, dejar vacío para no cambiar): ")
                activo = None
                if activo_input:
                    activo = activo_input == "1"

                usuarios_manager.actualizar_usuario(usuario_id, username, password, nombre_completo, rol, activo)
                print("Usuario actualizado exitosamente.")
                registrar_operacion(usuario_actual['username'], "Actualizar Usuario", f"Usuario ID: {usuario_id}")
            except ValueError as e:
                print(f"Error de validación: {e}")
                registrar_error(e, "Actualizar Usuario", usuario_actual['username'])
            except Exception as e:
                print(f"Error al actualizar usuario: {e}")
                registrar_error(e, "Actualizar Usuario", usuario_actual['username'])

        elif opcion == "4":
            try:
                usuario_id = int(input("ID del usuario a eliminar: "))
                usuarios_manager.eliminar_usuario(usuario_id)
                print("Usuario eliminado exitosamente (soft delete).")
                registrar_operacion(usuario_actual['username'], "Eliminar Usuario", f"Usuario ID: {usuario_id}")
            except Exception as e:
                print(f"Error al eliminar usuario: {e}")
                registrar_error(e, "Eliminar Usuario", usuario_actual['username'])

        elif opcion == "0":
            break

        else:
            print("Opción invalida. Intente de nuevo.")

# Menú de backup
def menu_backup():
    global usuario_actual
    # Solo administradores pueden acceder
    if not usuarios_manager.verificar_permiso(usuario_actual, 'admin'):
        print("No tiene permisos para acceder a esta sección.")
        return

    while True:
        print("\n--- MENU BACKUP ---")
        print("1. Crear backup")
        print("2. Listar backups")
        print("0. Volver al menu principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                crear_backup()
            except Exception as e:
                print(f"Error al crear backup: {e}")
                registrar_error(e, "Crear Backup", usuario_actual['username'])

        elif opcion == "2":
            try:
                backups = listar_backups()
                if backups:
                    print("\nBackups disponibles:")
                    for backup in backups:
                        print(f"Archivo: {backup['nombre']}, Fecha: {backup['fecha']}, Tamaño: {backup['tamano']} bytes")
                else:
                    print("No hay backups disponibles.")
            except Exception as e:
                print(f"Error al listar backups: {e}")
                registrar_error(e, "Listar Backups", usuario_actual['username'])

        elif opcion == "0":
            break

        else:
            print("Opción invalida. Intente de nuevo.")

# Menú principal
def menu_principal():
    global usuario_actual
    # Solicitar inicio de sesión al inicio
    while not usuario_actual:
        if not iniciar_sesion():
            retry = input("¿Desea intentar nuevamente? (s/n): ")
            if retry.lower() != 's':
                print("Saliendo del sistema...")
                return

    while True:
        print(f"\n=== MENU PRINCIPAL - SESIÓN: {usuario_actual['username']} ===")
        print("1. Clientes")
        print("2. Vehiculos")
        print("3. Empleados")
        print("4. Servicios")
        print("5. Repuestos")
        print("6. Cotizaciones")

        # Solo mostrar opciones de administración si es administrador
        if usuarios_manager.verificar_permiso(usuario_actual, 'admin'):
            print("7. Usuarios (Admin)")
            print("8. Backup (Admin)")

        print("0. Cerrar sesión")

        try:
            opcion = input("Seleccione una opcion: ")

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
            elif opcion == "7" and usuarios_manager.verificar_permiso(usuario_actual, 'admin'):
                menu_usuarios()
            elif opcion == "8" and usuarios_manager.verificar_permiso(usuario_actual, 'admin'):
                menu_backup()
            elif opcion == "0":
                print("Cerrando sesión...")
                registrar_acceso(usuario_actual['username'], "CERRADO", "Cierre de sesión")
                usuario_actual = None
                return  # Volver al inicio de sesión
            else:
                print("Opción invalida. Intente de nuevo.")
        except KeyboardInterrupt:
            print("\n\nSaliendo del sistema...")
            registrar_acceso(usuario_actual['username'], "INTERRUMPIDO", "Usuario interrumpió la ejecución")
            usuario_actual = None
            break
        except Exception as e:
            print(f"Error inesperado: {e}")
            registrar_error(e, "Menu Principal", usuario_actual['username'])