"""
Admin Controller
Handles admin-related business logic and reports
"""
from typing import Dict, List
from shs_registration.models.admin_model import AdminModel


class AdminController:
    """Controller for admin-related operations and reports"""
    
    def __init__(self, admin_model: AdminModel):
        self.admin_model = admin_model
    
    def get_registration_report(self) -> Dict:
        """Get total student registration report"""
        return self.admin_model.get_registration_report()
    
    def get_registration_status_report(self) -> List[Dict]:
        """Get registration status breakdown"""
        return self.admin_model.get_registration_status_report()
    
    def get_students_per_grade_level(self) -> List[Dict]:
        """Get student count per grade level"""
        return self.admin_model.get_students_per_grade_level()
    
    def get_students_per_track_strand(self) -> List[Dict]:
        """Get student count per track and strand"""
        return self.admin_model.get_students_per_track_strand()
    
    def get_document_submission_report(self) -> Dict:
        """Get document submission report"""
        return self.admin_model.get_document_submission_report()
    
    def get_registrar_activity_report(self) -> List[Dict]:
        """Get registrar activity report"""
        return self.admin_model.get_registrar_activity_report()
