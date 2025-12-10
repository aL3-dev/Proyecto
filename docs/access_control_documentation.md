# Sistema de Gestión de Taller Mecánico - Control de Acceso por Roles

## Descripción
Este sistema implementa un control de acceso basado en roles (RBAC - Role-Based Access Control) que define qué operaciones puede realizar cada tipo de usuario dentro del sistema.

## Roles y Privilegios

### 1. ADMINISTRADOR
**Descripción:** Usuario con acceso total al sistema

**Privilegios:**
- **Clientes:** Crear, leer, actualizar, eliminar
- **Vehículos:** Crear, leer, actualizar, eliminar
- **Empleados:** Crear, leer, actualizar, eliminar
- **Servicios:** Crear, leer, actualizar, eliminar
- **Repuestos:** Crear, leer, actualizar, eliminar
- **Cotizaciones:** Crear, leer, actualizar, eliminar
- **Usuarios:** Crear, leer, actualizar, eliminar (gestión de usuarios y permisos)
- **Administración:** Acceso a funciones administrativas

### 2. USUARIO
**Descripción:** Usuario con acceso limitado a funciones básicas del sistema

**Privilegios:**
- **Clientes:** Leer, actualizar
- **Vehículos:** Leer, actualizar
- **Empleados:** Leer
- **Servicios:** Crear, leer, actualizar
- **Repuestos:** Leer, actualizar
- **Cotizaciones:** Crear, leer
- **Usuarios:** Leer
- **Administración:** Sin acceso

### 3. INVITADO
**Descripción:** Usuario con acceso solo de lectura

**Privilegios:**
- **Clientes:** Leer
- **Vehículos:** Leer
- **Empleados:** Leer
- **Servicios:** Leer
- **Repuestos:** Leer
- **Cotizaciones:** Leer
- **Usuarios:** Leer
- **Administración:** Sin acceso

## Implementación Técnica

### Archivos Relevantes
1. `utils/access_control.py` - Contiene la lógica de control de acceso
2. `cli/menu.py` - Implementación del control de acceso en el menú principal
3. `managers/usuarios_manager.py` - Gestión de usuarios
4. `dba/security_policies.md` - Documentación de políticas de seguridad

### Estructura de Control
La implementación utiliza una clase `AccessControl` con:

- `PERMISSIONS`: Diccionario que define los privilegios por rol
- `tiene_permiso(usuario_rol, modulo, accion)`: Verifica si un rol tiene permiso para una acción
- `verificar_acceso(usuario_rol, modulo, accion)`: Verifica acceso antes de ejecutar operaciones
- `get_permisos_usuario(usuario_rol)`: Obtiene todos los permisos de un rol

### Ejemplo de Verificación
```python
from utils.access_control import AccessControl

# Verificar si un usuario ADMINISTRADOR puede crear clientes
if AccessControl.verificar_acceso('ADMINISTRADOR', 'clientes', 'create'):
    # Permitir la operación
    pass
else:
    # Denegar acceso
    raise PermissionError("Acceso denegado")
```

## Uso del Sistema

### Menú de Perfil
En el menú principal:
- Opción 8: Perfil - Permite cambiar temporalmente el rol para pruebas
- Muestra los permisos actuales del rol

### Control de Acceso en Acción
Cuando un usuario intenta acceder a una opción del menú:
1. El sistema verifica si el rol actual tiene permiso para leer ese módulo
2. Si tiene permiso, permite el acceso al menú correspondiente
3. Si no tiene permiso, muestra un mensaje de acceso denegado

## Seguridad Adicional

Además del control de acceso por roles, el sistema incluye:
- Validación de entradas de datos (carpetas `validaciones/`)
- Almacenamiento seguro de contraseñas (hash SHA-256)
- Sistema de auditoría para registrar operaciones críticas
- Consultas parametrizadas para prevenir inyección SQL

## Notas de Implementación

- En una implementación real, el rol del usuario se obtendría de la sesión de autenticación
- Actualmente, para pruebas, se puede cambiar el rol manualmente en el menú de perfil
- Los permisos se verifican en tiempo de ejecución antes de acceder a cada módulo
- El sistema sigue las políticas de seguridad definidas en `dba/security_policies.md`