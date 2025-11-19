# test/run_all_tests.py

import unittest
import sys
import os

# Añadir el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

def run_all_tests():
    """Ejecuta todas las pruebas unitarias del sistema"""
    print("Ejecutando todas las pruebas del sistema...")
    print("=" * 50)
    
    # Descubrir y ejecutar pruebas
    loader = unittest.TestLoader()
    start_dir = os.path.dirname(__file__)
    suite = loader.discover(start_dir, pattern='test_*.py')
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("=" * 50)
    print(f"Pruebas ejecutadas: {result.testsRun}")
    print(f"Pruebas exitosas: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Pruebas fallidas: {len(result.failures)}")
    print(f"Pruebas con error: {len(result.errors)}")
    
    if result.failures:
        print("\nPruebas fallidas:")
        for test, traceback in result.failures:
            print(f"- {test}")
    
    if result.errors:
        print("\nPruebas con error:")
        for test, traceback in result.errors:
            print(f"- {test}")
    
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)