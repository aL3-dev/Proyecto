"""
Repositorio para gestionar vehiculos en SQL Server
archivo: repositories/sql_server/vehiculo_repository.py
"""
import pyodbc
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sql_server.connection import get_sqlserver_connection


class VehiculoRepositorySQLServer(BaseRepository):
    """
    Repositorio para operaciones CRUD de vehiculos en SQL Server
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
        """Obtiene todos los vehiculos"""
        query = "SELECT * FROM vehiculos ORDER BY marca, modelo"
        return self.execute_query(query)

    def get_by_id(self, vehiculo_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un vehiculo por su ID"""
        query = "SELECT * FROM vehiculos WHERE id = ?"
        results = self.execute_query(query, (vehiculo_id,))
        return results[0] if results else None

    def get_by_placa(self, placa: str) -> Optional[Dict[str, Any]]:
        """Obtiene un vehiculo por su placa"""
        query = "SELECT * FROM vehiculos WHERE placa = ?"
        results = self.execute_query(query, (placa,))
        return results[0] if results else None

    def get_by_cliente_id(self, cliente_id: int) -> List[Dict[str, Any]]:
        """Obtiene vehiculos por ID de cliente"""
        query = "SELECT * FROM vehiculos WHERE cliente_id = ?"
        return self.execute_query(query, (cliente_id,))

    def create(self, placa: str, marca: str, modelo: str, anio: int, cliente_id: int) -> int:
        """Crea un nuevo vehiculo"""
        command = "INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id) VALUES (?, ?, ?, ?, ?); SELECT SCOPE_IDENTITY();"
        # Para este caso especial, ejecutamos el comando directamente para obtener el ID
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(command, (placa, marca, modelo, anio, cliente_id))
            conn.commit()
            last_id = cursor.fetchone()[0]
            return int(last_id)
        finally:
            conn.close()

    def update(self, vehiculo_id: int, placa: str, marca: str, modelo: str, anio: int, cliente_id: int) -> int:
        """Actualiza un vehiculo existente"""
        command = """
        UPDATE vehiculos 
        SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ? 
        WHERE id = ?
        """
        return self.execute_command(command, (placa, marca, modelo, anio, cliente_id, vehiculo_id))

    def delete(self, vehiculo_id: int) -> int:
        """Elimina un vehiculo"""
        command = "DELETE FROM vehiculos WHERE id = ?"
        return self.execute_command(command, (vehiculo_id,))