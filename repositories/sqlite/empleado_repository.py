"""
Repositorio para gestionar empleados en SQLite
archivo: repositories/sqlite/empleado_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class EmpleadoRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de empleados en SQLite
    """
    
    def get_connection(self):
        return get_sqlite_connection()

    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            # Convertir Row objects a diccionarios
            result = []
            for row in rows:
                result.append({key: row[key] for key in row.keys()})
            return result
        finally:
            conn.close()

    def execute_command(self, command: str, params: tuple = ()) -> int:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, params)
            conn.commit()
            # Devolver el ID del ultimo registro insertado
            return cursor.lastrowid if cursor.lastrowid else cursor.rowcount
        finally:
            conn.close()

    def execute_many(self, command: str, params_list: List[tuple]) -> int:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.executemany(command, params_list)
            conn.commit()
            return cursor.rowcount
        finally:
            conn.close()

    def get_all(self) -> List[Dict[str, Any]]:
        """Obtiene todos los empleados"""
        query = "SELECT * FROM empleados ORDER BY nombre"
        return self.execute_query(query)

    def get_by_id(self, empleado_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un empleado por su ID"""
        query = "SELECT * FROM empleados WHERE id = ?"
        results = self.execute_query(query, (empleado_id,))
        return results[0] if results else None

    def get_by_nombre(self, nombre: str) -> List[Dict[str, Any]]:
        """Obtiene empleados por nombre (busqueda parcial)"""
        query = "SELECT * FROM empleados WHERE nombre LIKE ?"
        return self.execute_query(query, (f'%{nombre}%',))

    def get_by_especialidad(self, especialidad: str) -> List[Dict[str, Any]]:
        """Obtiene empleados por especialidad"""
        query = "SELECT * FROM empleados WHERE especialidad LIKE ? ORDER BY nombre"
        return self.execute_query(query, (f'%{especialidad}%',))

    def create(self, nombre: str, especialidad: str) -> int:
        """Crea un nuevo empleado"""
        command = "INSERT INTO empleados (nombre, especialidad) VALUES (?, ?)"
        return self.execute_command(command, (nombre, especialidad))

    def update(self, empleado_id: int, nombre: str, especialidad: str) -> int:
        """Actualiza un empleado existente"""
        command = """
        UPDATE empleados
        SET nombre = ?, especialidad = ?
        WHERE id = ?
        """
        return self.execute_command(command, (nombre, especialidad, empleado_id))

    def delete(self, empleado_id: int) -> int:
        """Elimina un empleado"""
        command = "DELETE FROM empleados WHERE id = ?"
        return self.execute_command(command, (empleado_id,))