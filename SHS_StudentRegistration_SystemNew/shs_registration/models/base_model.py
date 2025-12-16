"""
Base Model Class
Provides common database operations for all models
"""
from typing import List, Optional
from shs_registration.db import connection


class BaseModel:
    """Base model class providing common database operations"""
    
    def __init__(self, connection_provider=connection.get_connection):
        """
        Initialize base model with connection provider
        
        Args:
            connection_provider: Callable that returns a database connection
        """
        self._get_conn = connection_provider

    def _execute(self, query: str, params: Optional[tuple] = None) -> int:
        """
        Execute an INSERT/UPDATE/DELETE query and return the lastrowid
        
        Args:
            query: SQL query string
            params: Optional tuple of parameters
            
        Returns:
            Last inserted row ID
            
        Raises:
            Exception: If query execution fails
        """
        conn = None
        cur = None
        try:
            conn = self._get_conn()
            cur = conn.cursor()
            cur.execute(query, params or ())
            lastrowid = cur.lastrowid
            # Connection uses autocommit=True, so no manual commit needed
            return lastrowid
        except Exception as e:
            raise e
        finally:
            try:
                if cur:
                    cur.close()
            except Exception:
                pass
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    def _fetchone(self, query: str, params: Optional[tuple] = None) -> Optional[dict]:
        """
        Execute a SELECT query and return one row as a dictionary
        
        Args:
            query: SQL query string
            params: Optional tuple of parameters
            
        Returns:
            Dictionary representing one row, or None if no row found
            
        Raises:
            Exception: If query execution fails
        """
        conn = None
        cur = None
        try:
            conn = self._get_conn()
            cur = conn.cursor(dictionary=True)
            cur.execute(query, params or ())
            row = cur.fetchone()
            return row
        except Exception as e:
            raise e
        finally:
            try:
                if cur:
                    cur.close()
            except Exception:
                pass
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    def _fetchall(self, query: str, params: Optional[tuple] = None) -> List[dict]:
        """
        Execute a SELECT query and return all rows as a list of dictionaries
        
        Args:
            query: SQL query string
            params: Optional tuple of parameters
            
        Returns:
            List of dictionaries representing rows (empty list if no rows)
            
        Raises:
            Exception: If query execution fails
        """
        conn = None
        cur = None
        try:
            conn = self._get_conn()
            cur = conn.cursor(dictionary=True)
            cur.execute(query, params or ())
            rows = cur.fetchall()
            return rows if rows else []
        except Exception as e:
            raise e
        finally:
            try:
                if cur:
                    cur.close()
            except Exception:
                pass
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
