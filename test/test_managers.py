# test/test_managers.py

import unittest
import os
import sys
import tempfile
import sqlite3
from unittest.mock import patch, MagicMock

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Importar los managers
from managers.clientes_manager import (
    validar_datos_cliente, agregar_cliente, listar_clientes,
    buscar_cliente_por_id, buscar_cliente_por_nombre,
    actualizar_cliente, eliminar_cliente
)
from managers.vehiculos_manager import (
    validar_datos_vehiculo, agregar_vehiculo, listar_vehiculos,
    buscar_vehiculo_por_id, buscar_vehiculos_por_cliente,
    actualizar_vehiculo, eliminar_vehiculo
)
from managers.empleados_manager import (
    validar_datos_empleado, agregar_empleado, listar_empleados,
    buscar_empleado_por_id, buscar_empleado_por_especialidad,
    actualizar_empleado, eliminar_empleado
)
from managers.servicios_manager import (
    validar_datos_servicio, agregar_servicio, listar_servicios,
    buscar_servicio_por_id, actualizar_servicio, eliminar_servicio,
    buscar_servicios_por_fecha
)
from managers.repuestos_manager import (
    validar_datos_repuesto, agregar_repuesto, listar_repuestos,
    buscar_repuesto_por_id, buscar_repuesto_por_proveedor,
    actualizar_repuesto, eliminar_repuesto
)
from managers.cotizaciones_manager import (
    validar_datos_cotizacion, agregar_cotizacion, listar_cotizaciones,
    buscar_cotizacion_por_id, actualizar_cotizacion, eliminar_cotizacion,
    buscar_cotizaciones_por_cliente
)
from managers.usuarios_manager import (
    validar_datos_usuario, hash_password, verificar_contrasena,
    crear_usuario, autenticar_usuario, listar_usuarios,
    buscar_usuario_por_id, actualizar_usuario, eliminar_usuario,
    cambiar_estado_usuario, verificar_permiso
)
from database.conexion import get_connection
from database.init_db import init_db

class TestClientesManager(unittest.TestCase):
    """Pruebas unitarias para el manager de clientes"""
    
    def setUp(self):
        # Crear base de datos temporal para pruebas
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        # Cambiar la conexión para usar la base de datos temporal
        import database.conexion
        database.conexion.settings.DB_PATH = self.temp_db.name
        
        # Inicializar la base de datos
        init_db()
    
    def tearDown(self):
        # Eliminar la base de datos temporal
        os.unlink(self.temp_db.name)
    
    def test_validar_datos_cliente_validos(self):
        """Prueba que la validación acepte datos válidos"""
        errores = validar_datos_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        self.assertEqual(errores, [])
    
    def test_validar_datos_cliente_sin_nombre(self):
        """Prueba que la validación detecte nombre vacío"""
        errores = validar_datos_cliente("", "Calle Falsa 123", "78945612")
        self.assertIn("El nombre es obligatorio", errores)
    
    def test_validar_datos_cliente_nombre_largo(self):
        """Prueba que la validación detecte nombre muy largo"""
        nombre_largo = "A" * 101
        errores = validar_datos_cliente(nombre_largo, "Calle Falsa 123", "78945612")
        self.assertIn("El nombre no puede exceder los 100 caracteres", errores)
    
    def test_validar_datos_cliente_telefono_invalido(self):
        """Prueba que la validación detecte teléfono con caracteres no válidos"""
        errores = validar_datos_cliente("Juan Pérez", "Calle Falsa 123", "78945612abc")
        self.assertIn("El teléfono contiene caracteres no válidos", errores)
    
    def test_agregar_cliente_exitoso(self):
        """Prueba que se pueda agregar un cliente exitosamente"""
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        
        clientes = listar_clientes()
        self.assertEqual(len(clientes), 1)
        self.assertEqual(clientes[0]["nombre"], "Juan Pérez")
    
    def test_agregar_cliente_datos_invalidos(self):
        """Prueba que se lance un error al intentar agregar cliente con datos inválidos"""
        with self.assertRaises(ValueError):
            agregar_cliente("", "Calle Falsa 123", "78945612")
    
    def test_buscar_cliente_por_id(self):
        """Prueba la búsqueda de cliente por ID"""
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        cliente = buscar_cliente_por_id(1)
        
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente["nombre"], "Juan Pérez")
    
    def test_actualizar_cliente(self):
        """Prueba la actualización de un cliente"""
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        actualizar_cliente(1, "María López", "Avenida Siempre Viva 123", "78945613")
        
        cliente = buscar_cliente_por_id(1)
        self.assertEqual(cliente["nombre"], "María López")
    
    def test_eliminar_cliente(self):
        """Prueba la eliminación de un cliente"""
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        
        clientes_antes = len(listar_clientes())
        eliminar_cliente(1)
        clientes_despues = len(listar_clientes())
        
        self.assertEqual(clientes_antes - 1, clientes_despues)


class TestVehiculosManager(unittest.TestCase):
    """Pruebas unitarias para el manager de vehículos"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        import database.conexion
        database.conexion.settings.DB_PATH = self.temp_db.name
        
        init_db()
        
        # Agregar un cliente para las pruebas
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
    
    def tearDown(self):
        os.unlink(self.temp_db.name)
    
    def test_validar_datos_vehiculo_validos(self):
        """Prueba que la validación acepte datos válidos de vehículo"""
        errores = validar_datos_vehiculo("ORU-123", "Toyota", "Corolla", 2020, 1)
        self.assertEqual(errores, [])
    
    def test_validar_datos_vehiculo_sin_placa(self):
        """Prueba que la validación detecte placa vacía"""
        errores = validar_datos_vehiculo("", "Toyota", "Corolla", 2020, 1)
        self.assertIn("La placa es obligatoria", errores)
    
    def test_agregar_vehiculo_exitoso(self):
        """Prueba que se pueda agregar un vehículo exitosamente"""
        agregar_vehiculo("ORU-123", "Toyota", "Corolla", 2020, 1)
        
        vehiculos = listar_vehiculos()
        self.assertEqual(len(vehiculos), 1)
        self.assertEqual(vehiculos[0]["placa"], "ORU-123")
    
    def test_buscar_vehiculo_por_id(self):
        """Prueba la búsqueda de vehículo por ID"""
        agregar_vehiculo("ORU-123", "Toyota", "Corolla", 2020, 1)
        vehiculo = buscar_vehiculo_por_id(1)
        
        self.assertIsNotNone(vehiculo)
        self.assertEqual(vehiculo["placa"], "ORU-123")


class TestUsuariosManager(unittest.TestCase):
    """Pruebas unitarias para el manager de usuarios"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        import database.conexion
        database.conexion.settings.DB_PATH = self.temp_db.name
        
        init_db()
    
    def tearDown(self):
        os.unlink(self.temp_db.name)
    
    def test_validar_datos_usuario_validos(self):
        """Prueba que la validación acepte datos válidos de usuario"""
        errores = validar_datos_usuario("usuario1", "password123", "Nombre Completo", "usuario")
        self.assertEqual(errores, [])
    
    def test_validar_datos_usuario_nombre_corto(self):
        """Prueba que la validación detecte contraseña muy corta"""
        errores = validar_datos_usuario("usuario1", "123", "Nombre Completo", "usuario")
        self.assertIn("La contraseña debe tener al menos 6 caracteres", errores)
    
    def test_hash_password(self):
        """Prueba que el hashing de contraseñas funcione"""
        password = "test_password"
        hashed = hash_password(password)
        
        self.assertIsInstance(hashed, str)
        self.assertGreater(len(hashed), len(password))
        self.assertTrue(verificar_contrasena(password, hashed))
    
    def test_crear_usuario_exitoso(self):
        """Prueba que se pueda crear un usuario exitosamente"""
        resultado = crear_usuario("test_user", "password123", "Test User", "usuario")
        
        self.assertTrue(resultado)
        
        usuarios = listar_usuarios()
        self.assertEqual(len(usuarios), 1)
        self.assertEqual(usuarios[0]["username"], "test_user")


class TestValidacionDatos(unittest.TestCase):
    """Pruebas de validación de datos para todos los managers"""
    
    def test_validacion_servicios(self):
        """Prueba la validación de datos para servicios"""
        errores = validar_datos_servicio("Cambio de aceite", 50.0, "2025-01-15", 1, 1)
        self.assertEqual(errores, [])
        
        # Probar con fecha inválida
        errores = validar_datos_servicio("Cambio de aceite", 50.0, "invalid_date", 1, 1)
        self.assertIn("La fecha debe tener el formato YYYY-MM-DD", errores)
    
    def test_validacion_repuestos(self):
        """Prueba la validación de datos para repuestos"""
        errores = validar_datos_repuesto("REP001", "Filtro", 25.5, 10, "Proveedor A")
        self.assertEqual(errores, [])
        
        # Probar con precio negativo
        errores = validar_datos_repuesto("REP001", "Filtro", -10, 10, "Proveedor A")
        self.assertIn("El precio no puede ser negativo", errores)
    
    def test_validacion_cotizaciones(self):
        """Prueba la validación de datos para cotizaciones"""
        errores = validar_datos_cotizacion("2025-01-15", 1, 150.0)
        self.assertEqual(errores, [])
        
        # Probar con fecha inválida
        errores = validar_datos_cotizacion("invalid_date", 1, 150.0)
        self.assertIn("La fecha debe tener el formato YYYY-MM-DD", errores)


if __name__ == '__main__':
    unittest.main()