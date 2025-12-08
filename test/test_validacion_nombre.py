import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from validaciones.validador_base import ValidadorBase

def test_validacion_nombres():
    validador = ValidadorBase()
    
    test_cases = [
        ("Juan Pérez", True, "Nombre con espacio"),
        ("Ana María", True, "Nombre con acento"),
        ("José Gómez", True, "Nombre con apóstrofo"),
        ("Carlos O'Neil", True, "Nombre con apóstrofo"),
        ("María Esther", True, "Nombre con espacio"),
        ("Pedro S.", True, "Nombre con punto"),
        ("Juan*Pérez", False, "Nombre con asterisco"),
        ("Ana&María", False, "Nombre con ampersand"),
        ("José@Gómez", False, "Nombre con arroba"),
        ("*&#@&^**)", False, "Solo caracteres especiales"),
        ("12345", False, "Solo números"),
        ("José123", False, "Nombre con números"),
        ("Ana María Gómez.", True, "Nombre completo con punto"),
        ("Carlos-Andrés", False, "Nombre con guión"),
        ("", False, "Cadena vacía"),
        ("A", False, "Nombre muy corto"),
        ("J", False, "Un solo carácter"),
        ("Jo", True, "Nombre de dos letras"),
        ("José María", True, "Nombre con dos nombres"),
    ]
    
    print("Pruebas de validación de nombres:")
    print("-" * 50)
    
    todas_correctas = True
    for nombre, esperado, descripcion in test_cases:
        resultado = validador.validar_nombre_bolivia(nombre)
        estado = "CORRECTO" if resultado == esperado else "ERROR"
        print(f"{estado} '{nombre}' -> {resultado} ({descripcion})")
        if resultado != esperado:
            todas_correctas = False

    print("-" * 50)
    print(f"Todas las pruebas pasaron: {todas_correctas}")
    return todas_correctas

if __name__ == "__main__":
    test_validacion_nombres()