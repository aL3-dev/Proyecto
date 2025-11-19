# Sistema de Gestión de Taller Mecánico - CLI

## Descripción

Sistema de gestión de taller mecánico reestructurado con enfoque en la administración de bases de datos, usando interfaz de línea de comandos (CLI). Implementa las mejores prácticas de seguridad, validación de datos, logging, backup y control de acceso.

## Características Principales

- **Sistema de autenticación de usuarios** con roles y permisos
- **Validación robusta de datos** en todas las operaciones
- **Sistema de logging** para auditoría de operaciones
- **Sistema de backup** automático de la base de datos
- **Sistema de migraciones** para la base de datos
- **Manejo robusto de errores** en todos los niveles
- **Control de acceso** basado en roles

## Estructura del Proyecto

```
Proyecto/
├── database/
│   ├── conexion.py           # Conexión a la base de datos
│   ├── init_db.py           # Inicialización de la base de datos
│   └── migraciones.py       # Sistema de migraciones
├── managers/
│   ├── clientes_manager.py  # Gestión de clientes
│   ├── vehiculos_manager.py # Gestión de vehículos
│   ├── empleados_manager.py # Gestión de empleados
│   ├── servicios_manager.py # Gestión de servicios
│   ├── repuestos_manager.py # Gestión de repuestos
│   ├── cotizaciones_manager.py # Gestión de cotizaciones
│   └── usuarios_manager.py  # Gestión de usuarios
├── utils/
│   ├── logs.py              # Sistema de logging
│   ├── backup.py            # Sistema de backup
│   ├── manejo_errores.py    # Manejo robusto de errores
│   └── helpers.py           # Funciones auxiliares
├── cli/
│   └── menu.py              # Interfaz de línea de comandos
├── config/
│   └── settings.py          # Configuración del sistema
├── logs/                    # Registros del sistema
├── backups/                 # Backups de la base de datos
├── main.py                  # Punto de entrada principal
├── inicializar_sistema.py   # Script de inicialización
└── Especialidad.md          # Documentación del proyecto
```

## Instalación y Configuración

1. Asegúrate de tener Python 3.6 o superior instalado
2. Instala las dependencias:
   ```
   pip install -r requirements/requirements.txt
   ```

3. Ejecuta el script de inicialización para crear la base de datos y el usuario administrador:
   ```
   python inicializar_sistema.py
   ```

4. Ejecuta el sistema:
   ```
   python main.py
   ```

## Credenciales por Defecto

Después de la inicialización, se crea un usuario administrador con las siguientes credenciales:

- **Usuario**: `admin`
- **Contraseña**: `admin123`

**¡IMPORTANTE!**: Cambia la contraseña por defecto después de iniciar sesión por primera vez.

## Funcionalidades por Rol

### Administrador
- Acceso completo a todas las funcionalidades
- Gestión de usuarios
- Gestión de backups
- Acceso a todas las operaciones

### Supervisor
- Acceso a todas las funciones de negocio
- No puede gestionar usuarios ni backups

### Usuario
- Acceso limitado a funciones básicas
- Sólo lectura y operaciones limitadas

## Validación de Datos

Todos los managers implementan validación de datos para garantizar la integridad de la información:

- **Clientes**: Validación de nombre, teléfono y dirección
- **Vehículos**: Validación de placa, marca, modelo, año y cliente
- **Empleados**: Validación de nombre, especialidad y teléfono
- **Servicios**: Validación de descripción, costo, fecha y relaciones
- **Repuestos**: Validación de código, nombre, precio, cantidad y proveedor
- **Cotizaciones**: Validación de fecha, cliente y total

## Sistema de Logging

Todas las operaciones importantes se registran en archivos de log:

- Operaciones CRUD
- Intentos de acceso
- Errores del sistema
- Operaciones de administración

Los logs se almacenan en la carpeta `logs/` con el formato `app_YYYYMMDD.log`.

## Sistema de Backup

- Creación manual de backups desde el menú de administración
- Listado de backups disponibles
- Sistema de restauración de backups
- Backups almacenados en la carpeta `backups/`

## Migraciones de Base de Datos

El sistema implementa un sistema de migraciones para gestionar cambios en el esquema de la base de datos sin perder datos.

## Seguridad

- Contraseñas almacenadas con hashing seguro (PBKDF2)
- Validación de entradas para prevenir inyecciones SQL
- Control de acceso basado en roles
- Sistema de logging para auditoría