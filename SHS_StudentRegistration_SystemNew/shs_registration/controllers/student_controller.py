"""
Student Controller
Handles student-related business logic
"""
from typing import Dict, Tuple, Optional
from shs_registration.models.account_model import AccountModel
from shs_registration.models.student_model import StudentModel
from shs_registration.models.parent_model import ParentModel
from shs_registration.models.registration_model import RegistrationModel
from shs_registration.controllers.auth_controller import AuthController


class StudentController:
    """Controller for student-related operations"""
    
    def __init__(self, account_model: AccountModel, student_model: StudentModel,
                 parent_model: ParentModel, registration_model: RegistrationModel,
                 auth_controller: AuthController):
        self.account_model = account_model
        self.student_model = student_model
        self.parent_model = parent_model
        self.registration_model = registration_model
        self.auth_controller = auth_controller
    
    def create_student_account(self, username: str, password: str, student_data: Dict) -> Tuple[bool, str, Optional[int]]:
        """
        Create student account with profile
        
        Returns: (success, message, student_id)
        """
        try:
            # Validate inputs
            lrn = student_data.get('LRN', '').strip()
            if not lrn:
                return False, "LRN is required", None
            
            if not username or not password:
                return False, "Username and password required", None
            
            # Check duplicates
            if self.auth_controller.username_exists(username):
                return False, "Username already exists", None
            
            if self.student_model.get_by_student_number(lrn):
                return False, "LRN already exists", None
            
            # Hash password
            pwd_hash = self.auth_controller.hash_password(password)
            
            # Create account
            account_id = self.account_model.create(username, pwd_hash, 'student')
            
            # Create parent if provided
            parent_id = None
            parent_name = f"{student_data.get('ParentFirstName', '')} {student_data.get('ParentLastName', '')}".strip()
            if parent_name and parent_name != ' ':
                parent_id = self.parent_model.create(student_data)
            
            # Create student record
            student_id = self.student_model.create(student_data, account_id, parent_id)
            
            # Create registration record
            self.registration_model.create(student_id)
            
            return True, f"Student created successfully (ID: {student_id})", student_id
            
        except Exception as e:
            return False, str(e), None
    
    def get_student_by_id(self, student_id: int) -> Optional[Dict]:
        """Get student record by ID"""
        return self.student_model.get_by_id(student_id)
    
    def get_student_by_account_id(self, account_id: int) -> Optional[Dict]:
        """Get student record by account ID"""
        return self.student_model.get_by_account_id(account_id)
    
    def update_student(self, student_id: int, student_data: Dict) -> Tuple[bool, str]:
        """Update student record"""
        try:
            success = self.student_model.update(student_id, student_data)
            if success:
                return True, "Student updated successfully"
            else:
                return False, "Failed to update student"
        except Exception as e:
            return False, str(e)
    
    def delete_student(self, student_id: int) -> Tuple[bool, str]:
        """Delete student record"""
        try:
            # Get student to find account_id
            student = self.student_model.get_by_id(student_id)
            if not student:
                return False, "Student not found"
            
            # Delete student (cascade should handle related records)
            success = self.student_model.delete(student_id)
            if success:
                # Delete account if exists
                account_id = student.get('account_id')
                if account_id:
                    self.account_model.delete(account_id)
                return True, "Student deleted successfully"
            else:
                return False, "Failed to delete student"
        except Exception as e:
            return False, str(e)
