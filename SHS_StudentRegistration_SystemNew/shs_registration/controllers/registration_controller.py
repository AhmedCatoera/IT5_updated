"""
Registration Controller
Handles registration-related business logic
"""
from typing import Dict, List, Optional, Tuple
from shs_registration.models.registration_model import RegistrationModel


class RegistrationController:
    """Controller for registration-related operations"""
    
    def __init__(self, registration_model: RegistrationModel):
        self.registration_model = registration_model
    
    def create_registration(self, student_id: int) -> Tuple[bool, str, Optional[int]]:
        """Create a new registration record"""
        try:
            registration_id = self.registration_model.create(student_id)
            return True, "Registration created successfully", registration_id
        except Exception as e:
            return False, str(e), None
    
    def get_registration_by_id(self, registration_id: int) -> Optional[Dict]:
        """Get registration record by ID"""
        return self.registration_model.get_by_id(registration_id)
    
    def get_all_registrations(self) -> List[Dict]:
        """Get all registration records with student info"""
        return self.registration_model.get_all()
    
    def get_registration_by_student_id(self, student_id: int) -> Optional[Dict]:
        """Get latest registration for a student"""
        return self.registration_model.get_by_student_id(student_id)
    
    def update_registration_status(self, registration_id: int, status: str, 
                                  notes: Optional[str] = None, registrar_id: Optional[int] = None) -> Tuple[bool, str]:
        """Update registration status"""
        try:
            success = self.registration_model.update_status(registration_id, status, notes, registrar_id)
            if success:
                return True, "Status updated"
            else:
                return False, "Invalid status or registration not found"
        except Exception as e:
            return False, str(e)
    
    def delete_registration(self, registration_id: int) -> Tuple[bool, str]:
        """Delete a registration record"""
        try:
            success = self.registration_model.delete(registration_id)
            if success:
                return True, "Registration deleted"
            else:
                return False, "Failed to delete registration"
        except Exception as e:
            return False, str(e)
    
    def get_registrations_by_status(self, status: str) -> List[Dict]:
        """Get all registrations with a specific status"""
        return self.registration_model.get_by_status(status)
    
    def get_monthly_registrations(self) -> List[Dict]:
        """Get monthly registration counts for graphs"""
        return self.registration_model.get_monthly_registrations()
