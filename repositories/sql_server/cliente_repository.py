"""
Repositorio para gestionar clientes en SQL Server
archivo: repositories/sql_server/cliente_repository.py
"""
import pyodbc
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sql_server.connection import get_sqlserver_connection


class ClienteRepositorySQLServer(BaseRepository):
    """
    Repositorio para operaciones CRUD de clientes en SQL Server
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

    def get_all(self) -> List[Dict[str, Any]]:
        """Obtiene todos los clientes"""
        query = "SELECT * FROM clientes ORDER BY nombre"
        return self.execute_query(query)

    def get_by_id(self, cliente_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un cliente por su ID"""
        query = "SELECT * FROM clientes WHERE id = ?"
        results = self.execute_query(query, (cliente_id,))
        return results[0] if results else None

    def get_by_nombre(self, nombre: str) -> List[Dict[str, Any]]:
        """Obtiene clientes por nombre (busqueda parcial)"""
        query = "SELECT * FROM clientes WHERE nombre LIKE ?"
        return self.execute_query(query, (f'%{nombre}%',))

    def create(self, nombre: str, direccion: str, telefono: str) -> int:
        """Crea un nuevo cliente"""
        command = "INSERT INTO clientes (nombre, direccion, telefono) VALUES (?, ?, ?); SELECT SCOPE_IDENTITY();"
        # Para este caso especial, ejecutamos el comando directamente para obtener el ID
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, (nombre, direccion, telefono))
            conn.commit()
            last_id = cursor.fetchone()[0]
            return int(last_id)
        finally:
            conn.close()

    def update(self, cliente_id: int, nombre: str, direccion: str, telefono: str) -> int:
        """Actualiza un cliente existente"""
        command = """
        UPDATE clientes 
        SET nombre = ?, direccion = ?, telefono = ? 
        WHERE id = ?
        """
        return self.execute_command(command, (nombre, direccion, telefono, cliente_id))

    def delete(self, cliente_id: int) -> int:
        """Elimina un cliente"""
        command = "DELETE FROM clientes WHERE id = ?"
        return self.execute_command(command, (cliente_id,))