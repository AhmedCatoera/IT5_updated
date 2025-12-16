"""
Auth Controller
Handles authentication and password operations
"""
from typing import Optional, Dict
from shs_registration.models.account_model import AccountModel
from shs_registration.models.student_model import StudentModel
import bcrypt


class AuthController:
    """Controller for authentication operations"""
    
    def __init__(self, account_model: AccountModel, student_model: StudentModel):
        self.account_model = account_model
        self.student_model = student_model
    
    def hash_password(self, password: str) -> str:
        """Hash a password using bcrypt"""
        try:
            return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        except Exception as e:
            raise RuntimeError(f"Password hashing failed: {e}")
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """Verify a password against its hash"""
        try:
            if isinstance(hashed, str):
                hashed = hashed.encode()
            return bcrypt.checkpw(password.encode(), hashed)
        except Exception:
            return False
    
    def login(self, username: str, password: str) -> Optional[Dict]:
        """
        Authenticate user and return user info dict or None
        
        Returns dict with keys: id, username, role, student_id (if student)
        """
        # Special admin account
        if username == 'admin' and password == 'admin':
            return {'id': 0, 'username': 'admin', 'role': 'admin'}
        
        # Find account
        account = self.account_model.get_by_username(username)
        if not account:
            return None
        
        # Verify password
        if not self.verify_password(password, account['password_hash']):
            return None
        
        # Build response
        result = {
            'id': account['id'],
            'username': account['username'],
            'role': account['role']
        }
        
        # For students, get student_id
        if account['role'] == 'student':
            student = self.student_model.get_by_account_id(account['id'])
            if student:
                result['student_id'] = student['id']
        
        return result
    
    def username_exists(self, username: str) -> bool:
        """Check if username already exists"""
        return self.account_model.username_exists(username)
