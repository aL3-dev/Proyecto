"""
Repositorio para gestionar auditoria en SQLite
archivo: repositories/sqlite/audit_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class AuditRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones de auditoria en SQLite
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

    def get_all_audits(self) -> List[Dict[str, Any]]:
        """Obtiene todos los registros de auditoria"""
        query = "SELECT * FROM auditoria ORDER BY fecha_hora DESC"
        return self.execute_query(query)

    def get_audits_by_table(self, table_name: str) -> List[Dict[str, Any]]:
        """Obtiene auditorias por tabla"""
        query = "SELECT * FROM auditoria WHERE tabla = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (table_name,))

    def get_audits_by_action(self, action: str) -> List[Dict[str, Any]]:
        """Obtiene auditorias por accion (INSERT, UPDATE, DELETE)"""
        query = "SELECT * FROM auditoria WHERE accion = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (action,))

    def get_audits_by_date_range(self, start_date: str, end_date: str) -> List[Dict[str, Any]]:
        """Obtiene auditorias en un rango de fechas"""
        query = "SELECT * FROM auditoria WHERE fecha_hora BETWEEN ? AND ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (start_date, end_date))

    def create_audit(self, table_name: str, action: str, registro_id: int, usuario: str) -> int:
        """Crea un nuevo registro de auditoria"""
        command = "INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario) VALUES (?, ?, ?, datetime('now'), ?)"
        return self.execute_command(command, (table_name, action, registro_id, usuario))

    def delete_old_audits(self, days_to_keep: int) -> int:
        """Elimina registros de auditoria antiguos"""
        command = "DELETE FROM auditoria WHERE fecha_hora < datetime('now', '-{} days')".format(days_to_keep)
        return self.execute_command(command)

    def get_recent_audits(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Obtiene los registros de auditoria mas recientes"""
        query = "SELECT * FROM auditoria ORDER BY fecha_hora DESC LIMIT ?"
        return self.execute_query(query, (limit,))

    def get_audits_by_user(self, usuario: str) -> List[Dict[str, Any]]:
        """Obtiene auditorias por usuario"""
        query = "SELECT * FROM auditoria WHERE usuario = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (usuario,))