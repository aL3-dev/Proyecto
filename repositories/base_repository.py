"""
Capa base de acceso a datos para el sistema de gestion de taller mecanico
archivo: base_repository.py
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Any, Dict


class BaseRepository(ABC):
    """
    Clase base abstracta para todos los repositorios del sistema.
    Define la interfaz comun para operaciones basicas de acceso a datos.
    """
    
    @abstractmethod
    def get_connection(self):
        """Obtiene una conexion a la base de datos"""
        pass

    @abstractmethod
    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        """Ejecuta una consulta SELECT y devuelve resultados"""
        pass

    @abstractmethod
    def execute_command(self, command: str, params: tuple = ()) -> int:
        """Ejecuta un comando INSERT, UPDATE o DELETE y devuelve el ID afectado"""
        pass

    @abstractmethod
    def execute_many(self, command: str, params_list: List[tuple]) -> int:
        """Ejecuta un comando multiples veces con diferentes parametros"""
        pass


class RepositoryFactory:
    """
    Fabrica de repositorios que permite crear instancias basadas en el tipo de base de datos
    """
    @staticmethod
    def create_cliente_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.cliente_repository import ClienteRepositorySQLite
            return ClienteRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.cliente_repository import ClienteRepositorySQLServer
            return ClienteRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_vehiculo_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.vehiculo_repository import VehiculoRepositorySQLite
            return VehiculoRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.vehiculo_repository import VehiculoRepositorySQLServer
            return VehiculoRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_empleado_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.empleado_repository import EmpleadoRepositorySQLite
            return EmpleadoRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.empleado_repository import EmpleadoRepositorySQLServer
            return EmpleadoRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_servicio_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.servicio_repository import ServicioRepositorySQLite
            return ServicioRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.servicio_repository import ServicioRepositorySQLServer
            return ServicioRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_repuesto_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.repuesto_repository import RepuestoRepositorySQLite
            return RepuestoRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.repuesto_repository import RepuestoRepositorySQLServer
            return RepuestoRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_telefono_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.telefono_repository import TelefonoRepositorySQLite
            return TelefonoRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.telefono_repository import TelefonoRepositorySQLServer
            return TelefonoRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_cotizacion_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.cotizacion_repository import CotizacionRepositorySQLite
            return CotizacionRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.cotizacion_repository import CotizacionRepositorySQLServer
            return CotizacionRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_user_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.user_repository import UserRepositorySQLite
            return UserRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.user_repository import UserRepositorySQLServer
            return UserRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_logs_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.logs_repository import LogsRepositorySQLite
            return LogsRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.logs_repository import LogsRepositorySQLServer
            return LogsRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")

    @staticmethod
    def create_audit_repository(db_type: str):
        if db_type.lower() == 'sqlite':
            from repositories.sqlite.audit_repository import AuditRepositorySQLite
            return AuditRepositorySQLite()
        elif db_type.lower() == 'sqlserver':
            from repositories.sql_server.audit_repository import AuditRepositorySQLServer
            return AuditRepositorySQLServer()
        else:
            raise ValueError(f"Tipo de base de datos no soportado: {db_type}")