"""
Repositorio para gestionar logs en SQLite
archivo: repositories/sqlite/logs_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class LogsRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones de logs en SQLite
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

    def get_all_logs(self) -> List[Dict[str, Any]]:
        """Obtiene todos los registros de logs"""
        query = "SELECT * FROM registros ORDER BY fecha_hora DESC"
        return self.execute_query(query)

    def get_logs_by_type(self, log_type: str) -> List[Dict[str, Any]]:
        """Obtiene logs por tipo"""
        query = "SELECT * FROM registros WHERE tipo = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (log_type,))

    def get_logs_by_user(self, user_id: int) -> List[Dict[str, Any]]:
        """Obtiene logs por usuario"""
        query = "SELECT * FROM registros WHERE usuario_id = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (user_id,))

    def get_logs_in_date_range(self, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        """Obtiene logs en un rango de fechas"""
        query = "SELECT * FROM registros WHERE fecha_hora BETWEEN ? AND ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (start_date, end_date))

    def create_log(self, log_type: str, descripcion: str, user_id: int, fecha_hora: str) -> int:
        """Crea un nuevo registro de log"""
        command = "INSERT INTO registros (tipo, descripcion, usuario_id, fecha_hora) VALUES (?, ?, ?, ?)"
        return self.execute_command(command, (log_type, descripcion, user_id, fecha_hora))

    def delete_old_logs(self, days_to_keep: int) -> int:
        """Elimina logs antiguos"""
        command = "DELETE FROM registros WHERE fecha_hora < datetime('now', '-{} days')".format(days_to_keep)
        return self.execute_command(command)

    def get_error_logs(self) -> List[Dict[str, Any]]:
        """Obtiene registros de error"""
        return self.get_logs_by_type('ERROR')

    def get_access_logs(self) -> List[Dict[str, Any]]:
        """Obtiene registros de acceso"""
        return self.get_logs_by_type('INGRESO')