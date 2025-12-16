"""
Parent Model
Handles parent/guardian-related database operations
"""
from typing import Optional, Dict
from shs_registration.models.base_model import BaseModel


class ParentModel(BaseModel):
    """Model for parent/guardian-related database operations"""
    
    def create(self, parent_data: Dict) -> int:
        """Create a new parent record"""
        full_name = f"{parent_data.get('ParentFirstName', '')} {parent_data.get('ParentLastName', '')}".strip()
        query = "INSERT INTO parents (full_name, phone, email, address) VALUES (%s, %s, %s, %s)"
        params = (
            full_name if full_name and full_name != ' ' else None,
            parent_data.get('ParentContact') or None,
            None,
            None
        )
        return self._execute(query, params)
    
    def get_by_id(self, parent_id: int) -> Optional[Dict]:
        """Get parent record by ID"""
        query = "SELECT id, full_name, phone, email, address FROM parents WHERE id = %s"
        return self._fetchone(query, (parent_id,))
    
    def update(self, parent_id: int, parent_data: Dict) -> bool:
        """Update parent record"""
        full_name = f"{parent_data.get('ParentFirstName', '')} {parent_data.get('ParentLastName', '')}".strip()
        query = "UPDATE parents SET full_name = %s, phone = %s, email = %s, address = %s WHERE id = %s"
        params = (
            full_name if full_name and full_name != ' ' else None,
            parent_data.get('ParentContact') or None,
            parent_data.get('Email') or None,
            parent_data.get('Address') or None,
            parent_id
        )
        try:
            self._execute(query, params)
            return True
        except Exception:
            return False
    
    def delete(self, parent_id: int) -> bool:
        """Delete parent record"""
        query = "DELETE FROM parents WHERE id = %s"
        try:
            self._execute(query, (parent_id,))
            return True
        except Exception:
            return False
