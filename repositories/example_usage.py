"""
Ejemplo de uso de la capa de repositorios
archivo: repositories/example_usage.py
"""

from repositories.base_repository import RepositoryFactory


def example_usage():
    """
    Ejemplo de como usar la capa de repositorios
    """
    print("Ejemplo de uso de la capa de repositorios")
    print("=" * 50)

    # Crear repositorio de clientes para SQLite
    cliente_repo = RepositoryFactory.create_cliente_repository('sqlite')

    # Crear un nuevo cliente
    print("Creando un nuevo cliente...")
    cliente_id = cliente_repo.create("Juan Perez", "Av. Cívica 123")
    print(f"Cliente creado con ID: {cliente_id}")

    # Obtener todos los clientes
    print("\nObteniendo todos los clientes...")
    clientes = cliente_repo.get_all()
    for cliente in clientes:
        print(f"ID: {cliente['id']}, Nombre: {cliente['nombre']}, Dirección: {cliente['direccion']}")

    # Obtener cliente por ID
    print(f"\nObteniendo cliente con ID {cliente_id}...")
    cliente = cliente_repo.get_by_id(cliente_id)
    if cliente:
        print(f"Cliente encontrado: {cliente['nombre']} - {cliente['direccion']}")

    # Actualizar cliente
    print(f"\nActualizando cliente con ID {cliente_id}...")
    rows_affected = cliente_repo.update(cliente_id, "Juan Pérez Actualizado", "Av. Cívica 456")
    print(f"Filas afectadas: {rows_affected}")

    # Obtener cliente actualizado
    cliente_actualizado = cliente_repo.get_by_id(cliente_id)
    print(f"Cliente actualizado: {cliente_actualizado['nombre']}")

    # Crear repositorio de telefonos
    telefono_repo = RepositoryFactory.create_telefono_repository('sqlite')

    # Crear un nuevo telefono para el cliente
    print(f"\nCreando un nuevo teléfono para el cliente {cliente_id}...")
    telefono_id = telefono_repo.create("70451234", cliente_id=cliente_id, tipo='cliente')
    print(f"Teléfono creado con ID: {telefono_id}")

    # Crear otro telefono para el cliente
    print(f"Creando otro teléfono para el cliente {cliente_id}...")
    telefono_id2 = telefono_repo.create("60451234", cliente_id=cliente_id, tipo='cliente')
    print(f"Teléfono 2 creado con ID: {telefono_id2}")

    # Obtener telefonos del cliente
    print(f"\nObteniendo telefonos del cliente {cliente_id}...")
    telefonos = telefono_repo.get_by_cliente_id(cliente_id)
    for telefono in telefonos:
        print(f"Teléfono: {telefono['telefono']}")

    # Crear repositorio de vehiculos
    vehiculo_repo = RepositoryFactory.create_vehiculo_repository('sqlite')

    # Crear un nuevo vehiculo para el cliente
    print(f"\nCreando un nuevo vehículo para el cliente {cliente_id}...")
    vehiculo_placa = "ABC-5678"
    vehiculo_repo.create(vehiculo_placa, "Toyota", "Corolla", 2015, cliente_id)
    print(f"Vehículo creado con placa: {vehiculo_placa}")

    # Obtener vehiculos del cliente
    print(f"\nObteniendo vehículos del cliente {cliente_id}...")
    vehiculos = vehiculo_repo.get_by_cliente_id(cliente_id)
    for vehiculo in vehiculos:
        print(f"Placa: {vehiculo['placa']}, Marca: {vehiculo['marca']}, Modelo: {vehiculo['modelo']}")

    # Crear repositorio de empleados
    empleado_repo = RepositoryFactory.create_empleado_repository('sqlite')

    # Crear un nuevo empleado
    print(f"\nCreando un nuevo empleado...")
    empleado_id = empleado_repo.create("Carlos Rodriguez", "Mecánico")
    print(f"Empleado creado con ID: {empleado_id}")

    # Crear telefono para empleado
    print(f"\nCreando un teléfono para el empleado {empleado_id}...")
    telefono_emp_id = telefono_repo.create("71234567", empleado_id=empleado_id, tipo='empleado')
    print(f"Teléfono de empleado creado con ID: {telefono_emp_id}")

    # Obtener telefonos del empleado
    print(f"\nObteniendo telefonos del empleado {empleado_id}...")
    telefonos_emp = telefono_repo.get_by_empleado_id(empleado_id)
    for telefono in telefonos_emp:
        print(f"Teléfono: {telefono['telefono']}")

    print("\nEjemplo completado.")


if __name__ == "__main__":
    example_usage()