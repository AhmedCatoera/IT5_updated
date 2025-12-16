"""
Account Model
Handles account-related database operations
"""
from typing import Optional
from shs_registration.models.base_model import BaseModel


class AccountModel(BaseModel):
    """Model for account-related database operations"""
    
    def create(self, username: str, password_hash: str, role: str) -> int:
        """Create a new account"""
        query = """INSERT INTO accounts (username, password_hash, role) 
                   VALUES (%s, %s, %s)"""
        return self._execute(query, (username, password_hash, role))

    def get_by_id(self, account_id: int) -> Optional[dict]:
        """Get account by ID"""
        query = "SELECT * FROM accounts WHERE id = %s"
        return self._fetchone(query, (account_id,))

    def get_by_username(self, username: str) -> Optional[dict]:
        """Get account by username"""
        query = "SELECT * FROM accounts WHERE username = %s"
        return self._fetchone(query, (username,))

    def update_role(self, account_id: int, role: str) -> bool:
        """Update account role"""
        query = "UPDATE accounts SET role = %s WHERE id = %s"
        try:
            self._execute(query, (role, account_id))
            return True
        except Exception:
            return False

    def delete(self, account_id: int) -> bool:
        """Delete an account"""
        query = "DELETE FROM accounts WHERE id = %s"
        try:
            self._execute(query, (account_id,))
            return True
        except Exception:
            return False
    
    def username_exists(self, username: str) -> bool:
        """Check if username already exists"""
        query = "SELECT id FROM accounts WHERE username = %s"
        result = self._fetchone(query, (username,))
        return result is not None
