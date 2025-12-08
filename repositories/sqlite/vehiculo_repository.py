"""
Repositorio para gestionar vehiculos en SQLite
archivo: repositories/sqlite/vehiculo_repository.py
"""
import sqlite3
from typing import List, Optional, Dict, Any
from repositories.base_repository import BaseRepository
from repositories.sqlite.connection import get_sqlite_connection


class VehiculoRepositorySQLite(BaseRepository):
    """
    Repositorio para operaciones CRUD de vehiculos en SQLite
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
        """Obtiene todos los vehiculos"""
        query = "SELECT * FROM vehiculos ORDER BY marca, modelo"
        return self.execute_query(query)

    def get_by_placa(self, placa: str) -> Optional[Dict[str, Any]]:
        """Obtiene un vehiculo por su placa"""
        query = "SELECT * FROM vehiculos WHERE placa = ?"
        results = self.execute_query(query, (placa,))
        return results[0] if results else None

    def get_by_cliente_id(self, cliente_id: int) -> List[Dict[str, Any]]:
        """Obtiene vehiculos por ID de cliente"""
        query = "SELECT * FROM vehiculos WHERE cliente_id = ? ORDER BY placa"
        return self.execute_query(query, (cliente_id,))

    def create(self, placa: str, marca: str, modelo: str, anio: int, cliente_id: int) -> int:
        """Crea un nuevo vehiculo"""
        command = "INSERT INTO vehiculos (placa, marca, modelo, anio, cliente_id) VALUES (?, ?, ?, ?, ?)"
        return self.execute_command(command, (placa, marca, modelo, anio, cliente_id))

    def update(self, placa_actual: str, nueva_placa: str, marca: str, modelo: str, anio: int, cliente_id: int) -> int:
        """Actualiza un vehiculo existente"""
        command = """
        UPDATE vehiculos
        SET placa = ?, marca = ?, modelo = ?, anio = ?, cliente_id = ?
        WHERE placa = ?
        """
        return self.execute_command(command, (nueva_placa, marca, modelo, anio, cliente_id, placa_actual))

    def delete(self, placa: str) -> int:
        """Elimina un vehiculo"""
        command = "DELETE FROM vehiculos WHERE placa = ?"
        return self.execute_command(command, (placa,))