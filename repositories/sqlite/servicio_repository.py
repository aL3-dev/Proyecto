"""
Repositorio para gestionar servicios en SQLite
archivo: repositories/sqlite/servicio_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class ServicioRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de servicios en SQLite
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
        """Obtiene todos los servicios"""
        query = "SELECT * FROM servicios ORDER BY fecha DESC"
        return self.execute_query(query)

    def get_by_id(self, servicio_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un servicio por su ID"""
        query = "SELECT * FROM servicios WHERE id = ?"
        results = self.execute_query(query, (servicio_id,))
        return results[0] if results else None

    def get_by_vehiculo_placa(self, vehiculo_placa: str) -> List[Dict[str, Any]]:
        """Obtiene servicios por placa de vehiculo"""
        query = "SELECT * FROM servicios WHERE vehiculo_placa = ? ORDER BY fecha DESC"
        return self.execute_query(query, (vehiculo_placa,))

    def get_by_empleado_id(self, empleado_id: int) -> List[Dict[str, Any]]:
        """Obtiene servicios por ID de empleado"""
        query = "SELECT * FROM servicios WHERE empleado_id = ? ORDER BY fecha DESC"
        return self.execute_query(query, (empleado_id,))

    def create(self, descripcion: str, costo: float, fecha: str, vehiculo_placa: str, empleado_id: int) -> int:
        """Crea un nuevo servicio"""
        command = "INSERT INTO servicios (descripcion, costo, fecha, vehiculo_placa, empleado_id) VALUES (?, ?, ?, ?, ?)"
        return self.execute_command(command, (descripcion, costo, fecha, vehiculo_placa, empleado_id))

    def update(self, servicio_id: int, descripcion: str, costo: float, fecha: str, vehiculo_placa: str, empleado_id: int) -> int:
        """Actualiza un servicio existente"""
        command = """
        UPDATE servicios
        SET descripcion = ?, costo = ?, fecha = ?, vehiculo_placa = ?, empleado_id = ?
        WHERE id = ?
        """
        return self.execute_command(command, (descripcion, costo, fecha, vehiculo_placa, empleado_id, servicio_id))

    def delete(self, servicio_id: int) -> int:
        """Elimina un servicio"""
        command = "DELETE FROM servicios WHERE id = ?"
        return self.execute_command(command, (servicio_id,))