import re

def validar_nombre_bolivia(nombre: str) -> bool:
    """Valida que un nombre cumpla con los patrones bolivianos"""
    if not isinstance(nombre, str) or len(nombre.strip()) == 0:
        return False
    
    patron = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ \\'\.]{2,100}$"
    return bool(re.match(patron, nombre.strip()))

# Pruebas
test_cases = [
    "Juan Pérez",
    "Ana María",
    "José Gómez",
    "Carlos O'Neil",
    "María Esther",
    "Pedro S.",
    "Juan*Pérez",
    "Ana&María", 
    "José@Gómez",
    "*&#@&^**)",
    "12345",
    "José123",
    "Ana María Gómez.",
    "Carlos-Andrés"  # Este debería fallar porque incluye guión
]

for test in test_cases:
    print(f"Nombre: '{test}' -> Válido: {validar_nombre_bolivia(test)}")