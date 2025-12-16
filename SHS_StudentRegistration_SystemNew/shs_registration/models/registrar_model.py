"""
Registrar Model
Handles registrar-related database operations
"""
from typing import Optional, Dict, List
from shs_registration.models.base_model import BaseModel


class RegistrarModel(BaseModel):
    """Model for registrar-related database operations"""
    
    def create(self, account_id: int, registrar_data: Dict) -> int:
        """Create a new registrar record"""
        full_name = f"{registrar_data.get('FirstName', '').strip()} {registrar_data.get('LastName', '').strip()}".strip()
        email = registrar_data.get('Email') or None
        office = registrar_data.get('Office') if registrar_data.get('Office') else None
        
        query = "INSERT INTO registrars (account_id, full_name, email, office) VALUES (%s, %s, %s, %s)"
        params = (account_id, full_name or None, email, office)
        return self._execute(query, params)
    
    def get_by_id(self, registrar_id: int) -> Optional[Dict]:
        """Get registrar record by ID"""
        query = """SELECT r.id, r.account_id, r.full_name, r.email, r.office, 
                          COALESCE(r.approved, 0) as approved, a.username
                   FROM registrars r
                   LEFT JOIN accounts a ON a.id = r.account_id
                   WHERE r.id = %s"""
        return self._fetchone(query, (registrar_id,))
    
    def get_by_account_id(self, account_id: int) -> Optional[Dict]:
        """Get registrar record by account ID"""
        query = """SELECT r.id, r.account_id, r.full_name, r.email, r.office,
                          COALESCE(r.approved, 0) as approved, a.username
                   FROM registrars r
                   LEFT JOIN accounts a ON a.id = r.account_id
                   WHERE r.account_id = %s LIMIT 1"""
        return self._fetchone(query, (account_id,))
    
    def get_pending(self) -> List[Dict]:
        """Get all pending registrar approvals"""
        try:
            # Try to use approved flag if it exists
            query = """SELECT r.id, r.account_id, r.full_name, r.email, a.username
                       FROM registrars r
                       LEFT JOIN accounts a ON a.id = r.account_id
                       WHERE COALESCE(r.approved, 0) = 0"""
            rows = self._fetchall(query)
        except Exception:
            # Fallback to account role check
            query = """SELECT r.id, r.account_id, r.full_name, r.email, a.username, a.role
                       FROM registrars r
                       LEFT JOIN accounts a ON a.id = r.account_id
                       WHERE a.role != 'registrar' OR a.role IS NULL"""
            rows = self._fetchall(query)
        
        results = []
        for row in rows:
            full_name = row.get('full_name', '') or ''
            parts = full_name.split()
            first = parts[0] if parts else ''
            last = ' '.join(parts[1:]) if len(parts) > 1 else ''
            
            results.append({
                'RegistrarID': row.get('id'),
                'AccountID': row.get('account_id'),
                'FirstName': first,
                'LastName': last,
                'Email': row.get('email', ''),
                'Username': row.get('username', '')
            })
        return results
    
    def approve(self, registrar_id: int) -> bool:
        """Approve a registrar account"""
        # First get the account_id
        registrar = self.get_by_id(registrar_id)
        if not registrar:
            return False
        
        account_id = registrar.get('account_id')
        if not account_id:
            return False
        
        # Update account role to 'registrar'
        try:
            query = "UPDATE accounts SET role = %s WHERE id = %s"
            self._execute(query, ('registrar', account_id))
        except Exception:
            pass
        
        # Set approved flag if exists
        try:
            query = "UPDATE registrars SET approved = 1 WHERE id = %s"
            self._execute(query, (registrar_id,))
        except Exception:
            pass
        
        return True
    
    def reject(self, registrar_id: int) -> bool:
        """Reject (delete) a registrar account"""
        # Get account_id first
        registrar = self.get_by_id(registrar_id)
        if not registrar:
            return False
        
        account_id = registrar.get('account_id')
        
        # Delete registrar record
        try:
            query = "DELETE FROM registrars WHERE id = %s"
            self._execute(query, (registrar_id,))
        except Exception:
            return False
        
        # Delete account if exists
        if account_id:
            try:
                query = "DELETE FROM accounts WHERE id = %s"
                self._execute(query, (account_id,))
            except Exception:
                pass
        
        return True
    
    def get_all(self) -> List[Dict]:
        """Get all registrars"""
        query = """SELECT r.id, r.account_id, r.full_name, r.email, r.office,
                          COALESCE(r.approved, 0) as approved, a.username
                   FROM registrars r
                   LEFT JOIN accounts a ON a.id = r.account_id
                   ORDER BY r.full_name"""
        return self._fetchall(query)
