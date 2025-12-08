"""
Repositorio para gestionar auditoria en SQL Server
archivo: repositories/sql_server/audit_repository.py
"""
import pyodbc
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sql_server.connection import get_sqlserver_connection


class AuditRepositorySQLServer(BaseRepository):
    """
    Repositorio para operaciones de auditoria en SQL Server
    """
    
    def get_connection(self):
        return get_sqlserver_connection()

    def execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params)
            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchall()
            # Convertir resultados a lista de diccionarios
            result = []
            for row in rows:
                result.append(dict(zip(columns, row)))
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
            cursor.execute("SELECT SCOPE_IDENTITY()")
            last_id = cursor.fetchone()[0]
            return int(last_id) if last_id else cursor.rowcount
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
        command = "INSERT INTO auditoria (tabla, accion, registro_id, fecha_hora, usuario) VALUES (?, ?, ?, GETDATE(), ?); SELECT SCOPE_IDENTITY();"
        # Para este caso especial, ejecutamos el comando directamente para obtener el ID
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, (table_name, action, registro_id, usuario))
            conn.commit()
            last_id = cursor.fetchone()[0]
            return int(last_id)
        finally:
            conn.close()

    def delete_old_audits(self, days_to_keep: int) -> int:
        """Elimina registros de auditoria antiguos"""
        command = "DELETE FROM auditoria WHERE fecha_hora < DATEADD(day, -{}, GETDATE())".format(days_to_keep)
        return self.execute_command(command)

    def get_recent_audits(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Obtiene los registros de auditoria mas recientes"""
        query = "SELECT TOP (?) * FROM auditoria ORDER BY fecha_hora DESC"
        return self.execute_query(query, (limit,))

    def get_audits_by_user(self, usuario: str) -> List[Dict[str, Any]]:
        """Obtiene auditorias por usuario"""
        query = "SELECT * FROM auditoria WHERE usuario = ? ORDER BY fecha_hora DESC"
        return self.execute_query(query, (usuario,))