"""
Repositorio para gestionar cotizaciones en SQLite
archivo: repositories/sqlite/cotizacion_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class CotizacionRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de cotizaciones en SQLite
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
        """Obtiene todas las cotizaciones"""
        query = "SELECT * FROM cotizaciones ORDER BY fecha DESC"
        return self.execute_query(query)

    def get_by_id(self, cotizacion_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene una cotización por su ID"""
        query = "SELECT * FROM cotizaciones WHERE id = ?"
        results = self.execute_query(query, (cotizacion_id,))
        return results[0] if results else None

    def get_by_cliente_id(self, cliente_id: int) -> List[Dict[str, Any]]:
        """Obtiene cotizaciones por ID de cliente"""
        query = "SELECT * FROM cotizaciones WHERE cliente_id = ? ORDER BY fecha DESC"
        return self.execute_query(query, (cliente_id,))

    def create(self, fecha: str, cliente_id: int, total: float) -> int:
        """Crea una nueva cotización"""
        command = "INSERT INTO cotizaciones (fecha, cliente_id, total) VALUES (?, ?, ?)"
        return self.execute_command(command, (fecha, cliente_id, total))

    def update(self, cotizacion_id: int, fecha: str, cliente_id: int, total: float) -> int:
        """Actualiza una cotización existente"""
        command = """
        UPDATE cotizaciones
        SET fecha = ?, cliente_id = ?, total = ?
        WHERE id = ?
        """
        return self.execute_command(command, (fecha, cliente_id, total, cotizacion_id))

    def delete(self, cotizacion_id: int) -> int:
        """Elimina una cotización"""
        command = "DELETE FROM cotizaciones WHERE id = ?"
        return self.execute_command(command, (cotizacion_id,))