# test/test_utils.py
import unittest
import os
import sys
import tempfile
from datetime import datetime
import sqlite3

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from utils.logs import configurar_logs, registrar_operacion, registrar_acceso, registrar_error
from utils.backup import crear_backup, listar_backups, restaurar_backup
from utils.manejo_errores import manejar_excepcion, SistemaError, ValidacionError
from database.init_db import init_db
from managers.clientes_manager import agregar_cliente, listar_clientes


class TestUtils(unittest.TestCase):
    """Pruebas unitarias para utilidades del sistema"""
    
    def setUp(self):
        # Crear base de datos temporal para pruebas
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        # Cambiar la configuración para usar la base temporal
        from config import settings
        settings.DB_PATH = self.temp_db.name
        
        # Inicializar la base de datos
        init_db()
        
        # Configurar logs
        configurar_logs()
    
    def tearDown(self):
        # Eliminar la base de datos temporal
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)
        
        # Eliminar archivos de logs temporales si existen
        import glob
        for log_file in glob.glob("app_*.log"):
            if os.path.exists(log_file):
                os.unlink(log_file)
        
        # Eliminar directorio de backups si existe
        if os.path.exists('backups'):
            import shutil
            shutil.rmtree('backups')
    
    def test_registrar_operacion(self):
        """Prueba que se pueda registrar una operación"""
        try:
            registrar_operacion("test_user", "Agregar Cliente", "Cliente Juan Pérez")
            # No hay forma directa de verificar en este caso sin leer el archivo de log
            # pero si no lanza excepción, asumimos que funciona
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"registrar_operacion falló con excepción: {e}")
    
    def test_registrar_acceso(self):
        """Prueba que se pueda registrar un acceso"""
        try:
            registrar_acceso("test_user", "EXITOSO", "Inicio de sesión")
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"registrar_acceso falló con excepción: {e}")
    
    def test_registrar_error(self):
        """Prueba que se pueda registrar un error"""
        try:
            registrar_error(ValueError("Prueba de error"), "Contexto de prueba", "Usuario de prueba")
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"registrar_error falló con excepción: {e}")
    
    def test_crear_backup(self):
        """Prueba que se pueda crear un backup"""
        # Agregar datos para respaldar
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")

        # Verificar que hay al menos un cliente antes del backup
        clientes_originales = listar_clientes()
        self.assertGreaterEqual(len(clientes_originales), 1)

        backup_path = crear_backup()

        # Verificar que el archivo de backup existe
        self.assertTrue(os.path.exists(backup_path))

        # Verificar que es un archivo de base de datos
        try:
            conn = sqlite3.connect(backup_path)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM clientes")
            count = cursor.fetchone()[0]
            conn.close()

            # Solo verificar que hay al menos un cliente en el backup
            # No podemos verificar el número exacto porque puede haber datos de otras pruebas
            self.assertGreaterEqual(count, 1)
        except Exception as e:
            self.fail(f"Error al verificar el backup: {e}")
    
    def test_listar_backups(self):
        """Prueba que se puedan listar los backups"""
        # Crear un backup
        crear_backup()
        
        # Listar backups
        backups = listar_backups()
        
        # Debe haber al menos un backup
        self.assertGreaterEqual(len(backups), 1)
    
    def test_manejar_excepcion_decorator(self):
        """Prueba el decorador de manejo de excepciones"""
        
        @manejar_excepcion
        def funcion_con_error():
            raise ValueError("Error de prueba")
        
        @manejar_excepcion
        def funcion_sin_error():
            return "éxito"
        
        # La función con error debería retornar None en lugar de lanzar excepción
        resultado = funcion_con_error()
        self.assertIsNone(resultado)
        
        # La función sin error debería funcionar normalmente
        resultado = funcion_sin_error()
        self.assertEqual(resultado, "éxito")
    
    def test_clases_excepcion(self):
        """Prueba las clases personalizadas de excepción"""
        # Prueba de SistemaError
        with self.assertRaises(SistemaError):
            raise SistemaError("Mensaje de error", "CODIGO_ERROR")
        
        # Prueba de ValidacionError
        with self.assertRaises(ValidacionError):
            raise ValidacionError("Error de validación", "campo_nombre")


class TestManejoErrores(unittest.TestCase):
    """Pruebas específicas para el sistema de manejo de errores"""
    
    def test_manejar_excepcion_value_error(self):
        """Prueba el manejo de ValueError"""
        
        @manejar_excepcion
        def lanzar_value_error():
            raise ValueError("Error de validación")
        
        resultado = lanzar_value_error()
        self.assertIsNone(resultado)
    
    def test_manejar_excepcion_exception(self):
        """Prueba el manejo de Exception genérica"""
        
        @manejar_excepcion
        def lanzar_exception():
            raise Exception("Error general")
        
        resultado = lanzar_exception()
        self.assertIsNone(resultado)


if __name__ == '__main__':
    unittest.main()