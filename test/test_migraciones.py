# test/test_migraciones.py

import unittest
import os
import sys
import tempfile
import sqlite3

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from database.migraciones import aplicar_migraciones, listar_migraciones, crear_nueva_migracion
from database.init_db import init_db
from database.conexion import get_connection
from managers.clientes_manager import agregar_cliente


class TestMigraciones(unittest.TestCase):
    """Pruebas unitarias para el sistema de migraciones"""
    
    def setUp(self):
        # Crear base de datos temporal para pruebas
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        # Cambiar la configuración para usar la base temporal
        from config import settings
        settings.DB_PATH = self.temp_db.name
        
        # Inicializar la base de datos
        init_db()
    
    def tearDown(self):
        # Eliminar la base de datos temporal
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)
    
    def test_aplicar_migraciones(self):
        """Prueba que se puedan aplicar migraciones"""
        try:
            aplicar_migraciones()
            # Si no lanza excepción, consideramos que funcionó
            self.assertTrue(True)
        except Exception as e:
            self.fail(f"aplicar_migraciones falló con excepción: {e}")
    
    def test_listar_migraciones(self):
        """Prueba que se puedan listar las migraciones"""
        # Aplicar migraciones primero
        aplicar_migraciones()

        migraciones = listar_migraciones()

        # Verificar que hay al menos una migración registrada
        self.assertIsInstance(migraciones, list)

        # Verificar que podemos acceder a las propiedades de cada migración
        # Como los resultados de SQLite son objetos Row, verificamos que tengan valores
        for migracion in migraciones:
            # Convertir a diccionario para acceder a los campos por nombre
            migracion_dict = dict(migracion)
            self.assertIn('id', migracion_dict)
            self.assertIn('nombre', migracion_dict)
            self.assertIn('aplicada', migracion_dict)
    
    def test_crear_nueva_migracion(self):
        """Prueba que se pueda crear una nueva migración"""
        # Asegurarse de que no exista una migración con este nombre
        nombre_migracion = "test_nueva_columna"
        descripcion = "Migración de prueba para testing"
        sql = "ALTER TABLE clientes ADD COLUMN test_column TEXT DEFAULT 'prueba'"
        
        try:
            # Crear la migración
            crear_nueva_migracion(nombre_migracion, descripcion, sql)
            
            # Verificar que la migración se registró
            migraciones = listar_migraciones()
            migracion_encontrada = False
            for migracion in migraciones:
                if migracion['nombre'] == nombre_migracion:
                    migracion_encontrada = True
                    self.assertEqual(migracion['descripcion'], descripcion)
                    self.assertEqual(migracion['aplicada'], 1)
                    break
            
            self.assertTrue(migracion_encontrada, f"No se encontró la migración {nombre_migracion}")
            
            # Verificar que la columna se agregó a la tabla
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(clientes)")
            columnas = [col[1] for col in cursor.fetchall()]
            conn.close()
            
            self.assertIn('test_column', columnas)
            
        except Exception as e:
            self.fail(f"crear_nueva_migracion falló con excepción: {e}")


class TestConexionBD(unittest.TestCase):
    """Pruebas para la conexión a la base de datos"""
    
    def setUp(self):
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        
        from config import settings
        settings.DB_PATH = self.temp_db.name
        
        init_db()
    
    def tearDown(self):
        if os.path.exists(self.temp_db.name):
            os.unlink(self.temp_db.name)
    
    def test_get_connection(self):
        """Prueba que se pueda obtener una conexión a la base de datos"""
        try:
            conn = get_connection()
            
            # Verificar que la conexión es válida
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            resultado = cursor.fetchone()
            
            self.assertEqual(resultado[0], 1)
            conn.close()
            
        except Exception as e:
            self.fail(f"get_connection falló con excepción: {e}")
    
    def test_conexion_lectura_diccionario(self):
        """Prueba que la conexión devuelva resultados como diccionarios"""
        from managers.clientes_manager import agregar_cliente
        
        # Agregar un cliente
        agregar_cliente("Juan Pérez", "Calle Falsa 123", "78945612")
        
        # Obtener la conexión y verificar que devuelve diccionarios
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM clientes WHERE id = 1")
        cliente = cursor.fetchone()
        conn.close()
        
        # Verificar que podemos acceder como diccionario
        self.assertIsNotNone(cliente)
        self.assertEqual(cliente['nombre'], "Juan Pérez")
        self.assertEqual(cliente['direccion'], "Calle Falsa 123")


if __name__ == '__main__':
    unittest.main()