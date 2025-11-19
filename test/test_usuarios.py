# test/test_usuarios.py

import unittest
import os
import sys
import tempfile
from unittest.mock import patch

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from managers.usuarios_manager import (
    crear_usuario, autenticar_usuario, listar_usuarios,
    buscar_usuario_por_id, actualizar_usuario, eliminar_usuario,
    cambiar_estado_usuario, verificar_permiso, validar_datos_usuario
)
from database.init_db import init_db


class TestUsuariosManager(unittest.TestCase):
    """Pruebas unitarias para el manager de usuarios"""
    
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
    
    def test_validar_datos_usuario_validos(self):
        """Prueba que la validación acepte datos válidos de usuario"""
        errores = validar_datos_usuario("usuario1", "password123", "Nombre Completo", "usuario")
        self.assertEqual(errores, [])
    
    def test_validar_datos_usuario_username_invalido(self):
        """Prueba que la validación detecte username con caracteres inválidos"""
        errores = validar_datos_usuario("user@name", "password123", "Nombre Completo", "usuario")
        self.assertIn("El nombre de usuario solo puede contener letras, números, guiones bajos, puntos y guiones", errores)
    
    def test_validar_datos_usuario_contrasena_corta(self):
        """Prueba que la validación detecte contraseña muy corta"""
        errores = validar_datos_usuario("usuario1", "12345", "Nombre Completo", "usuario")
        self.assertIn("La contraseña debe tener al menos 6 caracteres", errores)
    
    def test_validar_datos_usuario_rol_invalido(self):
        """Prueba que la validación detecte rol no válido"""
        errores = validar_datos_usuario("usuario1", "password123", "Nombre Completo", "invalid_role")
        self.assertIn("El rol debe ser 'administrador', 'usuario' o 'supervisor'", errores)
    
    def test_crear_usuario_exitoso(self):
        """Prueba que se pueda crear un usuario exitosamente"""
        resultado = crear_usuario("test_user", "password123", "Test User", "usuario")
        
        self.assertTrue(resultado)
        
        # Verificar que el usuario existe
        usuarios = listar_usuarios()
        self.assertEqual(len(usuarios), 1)
        self.assertEqual(usuarios[0]['username'], "test_user")
    
    def test_crear_usuario_datos_invalidos(self):
        """Prueba que se lance un error al crear usuario con datos inválidos"""
        with self.assertRaises(ValueError):
            crear_usuario("", "password123", "Test User", "usuario")
    
    def test_autenticar_usuario_exitoso(self):
        """Prueba que se pueda autenticar un usuario exitosamente"""
        # Crear usuario primero
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Autenticar
        usuario = autenticar_usuario("test_user", "password123")
        
        self.assertIsNotNone(usuario)
        self.assertEqual(usuario['username'], "test_user")
    
    def test_autenticar_usuario_contrasena_incorrecta(self):
        """Prueba que la autenticación falle con contraseña incorrecta"""
        # Crear usuario primero
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Intentar autenticar con contraseña incorrecta
        usuario = autenticar_usuario("test_user", "wrong_password")
        
        self.assertIsNone(usuario)
    
    def test_autenticar_usuario_no_existente(self):
        """Prueba que la autenticación falle con usuario no existente"""
        usuario = autenticar_usuario("nonexistent_user", "password123")
        
        self.assertIsNone(usuario)
    
    def test_buscar_usuario_por_id(self):
        """Prueba la búsqueda de usuario por ID"""
        # Crear usuario
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Buscar por ID
        usuario = buscar_usuario_por_id(1)
        
        self.assertIsNotNone(usuario)
        self.assertEqual(usuario['username'], "test_user")
    
    def test_actualizar_usuario(self):
        """Prueba la actualización de usuario"""
        # Crear usuario
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Actualizar
        actualizar_usuario(1, "updated_user", "newpassword456", "Updated Name", "supervisor")
        
        # Verificar cambios
        usuario = buscar_usuario_por_id(1)
        self.assertEqual(usuario['username'], "updated_user")
        self.assertEqual(usuario['rol'], "supervisor")
        self.assertEqual(usuario['nombre_completo'], "Updated Name")
    
    def test_eliminar_usuario_soft_delete(self):
        """Prueba la eliminación de usuario (soft delete)"""
        # Crear usuario
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Verificar que existe
        usuarios_antes = len(listar_usuarios())
        self.assertEqual(usuarios_antes, 1)
        
        # Eliminar
        eliminar_usuario(1)
        
        # Verificar que ya no aparece en la lista (soft delete)
        usuarios_despues = len(listar_usuarios())
        self.assertEqual(usuarios_despues, 0)
    
    def test_cambiar_estado_usuario(self):
        """Prueba el cambio de estado de usuario"""
        # Crear usuario
        crear_usuario("test_user", "password123", "Test User", "usuario")
        
        # Cambiar estado a inactivo
        cambiar_estado_usuario(1, False)
        
        # Verificar que el usuario no esté activo
        usuario = buscar_usuario_por_id(1)
        self.assertEqual(usuario['activo'], 0)
        
        # Cambiar estado a activo
        cambiar_estado_usuario(1, True)
        
        # Verificar que el usuario esté activo
        usuario = buscar_usuario_por_id(1)
        self.assertEqual(usuario['activo'], 1)
    
    def test_verificar_permiso_lectura(self):
        """Prueba la verificación de permiso de lectura"""
        # Usuario con cualquier rol debe tener permiso de lectura
        usuario_admin = {'rol': 'administrador'}
        usuario_supervisor = {'rol': 'supervisor'}
        usuario_normal = {'rol': 'usuario'}
        
        self.assertTrue(verificar_permiso(usuario_admin, 'lectura'))
        self.assertTrue(verificar_permiso(usuario_supervisor, 'lectura'))
        self.assertTrue(verificar_permiso(usuario_normal, 'lectura'))
    
    def test_verificar_permiso_escritura(self):
        """Prueba la verificación de permiso de escritura"""
        # Solo supervisor y administrador deben tener permiso de escritura
        usuario_admin = {'rol': 'administrador'}
        usuario_supervisor = {'rol': 'supervisor'}
        usuario_normal = {'rol': 'usuario'}
        
        self.assertTrue(verificar_permiso(usuario_admin, 'escritura'))
        self.assertTrue(verificar_permiso(usuario_supervisor, 'escritura'))
        self.assertFalse(verificar_permiso(usuario_normal, 'escritura'))
    
    def test_verificar_permiso_admin(self):
        """Prueba la verificación de permiso de administrador"""
        # Solo administrador debe tener permiso de admin
        usuario_admin = {'rol': 'administrador'}
        usuario_supervisor = {'rol': 'supervisor'}
        usuario_normal = {'rol': 'usuario'}
        
        self.assertTrue(verificar_permiso(usuario_admin, 'admin'))
        self.assertFalse(verificar_permiso(usuario_supervisor, 'admin'))
        self.assertFalse(verificar_permiso(usuario_normal, 'admin'))
    
    def test_verificar_permiso_sin_usuario(self):
        """Prueba que verificar_permiso retorne False si no hay usuario"""
        self.assertFalse(verificar_permiso(None, 'lectura'))
        self.assertFalse(verificar_permiso(None, 'escritura'))
        self.assertFalse(verificar_permiso(None, 'admin'))


if __name__ == '__main__':
    unittest.main()