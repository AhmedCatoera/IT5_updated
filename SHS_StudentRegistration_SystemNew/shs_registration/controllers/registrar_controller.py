"""
Registrar Controller
Handles registrar-related business logic
"""
from typing import Dict, Tuple, Optional
from shs_registration.models.account_model import AccountModel
from shs_registration.models.registrar_model import RegistrarModel
from shs_registration.controllers.auth_controller import AuthController


class RegistrarController:
    """Controller for registrar-related operations"""
    
    def __init__(self, account_model: AccountModel, registrar_model: RegistrarModel,
                 auth_controller: AuthController):
        self.account_model = account_model
        self.registrar_model = registrar_model
        self.auth_controller = auth_controller
    
    def create_registrar_account(self, username: str, password: str, registrar_data: Dict) -> Tuple[bool, str]:
        """
        Create a registrar account and registrar profile
        
        Returns (success, message)
        """
        try:
            # Basic validation
            if not username or not password:
                return False, 'Username and password are required'
            
            # Check duplicate username
            if self.auth_controller.username_exists(username):
                return False, 'Username already exists'
            
            # Hash password and create account with role 'registrar'
            pwd_hash = self.auth_controller.hash_password(password)
            account_id = self.account_model.create(username, pwd_hash, 'registrar')
            
            # Create registrar profile
            self.registrar_model.create(account_id, registrar_data)
            
            return True, 'Registrar account created successfully'
            
        except Exception as e:
            return False, str(e)
    
    def get_registrar_by_id(self, registrar_id: int) -> Optional[Dict]:
        """Get registrar record by ID"""
        return self.registrar_model.get_by_id(registrar_id)
    
    def get_registrar_by_account_id(self, account_id: int) -> Optional[Dict]:
        """Get registrar record by account ID"""
        return self.registrar_model.get_by_account_id(account_id)
    
    def get_pending_registrars(self) -> list:
        """Get all pending registrar approvals"""
        return self.registrar_model.get_pending()
    
    def approve_registrar(self, registrar_id: int) -> Tuple[bool, str]:
        """Approve a registrar account"""
        try:
            success = self.registrar_model.approve(registrar_id)
            if success:
                return True, 'Registrar account approved.'
            else:
                return False, 'Registrar not found'
        except Exception as e:
            return False, str(e)
    
    def reject_registrar(self, registrar_id: int) -> Tuple[bool, str]:
        """Reject (delete) a registrar account"""
        try:
            success = self.registrar_model.reject(registrar_id)
            if success:
                return True, 'Registrar account rejected and removed.'
            else:
                return False, 'Registrar not found'
        except Exception as e:
            return False, str(e)
