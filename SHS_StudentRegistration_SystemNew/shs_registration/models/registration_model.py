"""
Registration Model
Handles registration-related database operations
"""
from typing import Optional, Dict, List
from shs_registration.models.base_model import BaseModel


class RegistrationModel(BaseModel):
    """Model for registration-related database operations"""
    
    def create(self, student_id: int) -> int:
        """Create a new registration record"""
        query = "INSERT INTO registration_records (student_id) VALUES (%s)"
        return self._execute(query, (student_id,))
    
    def get_by_id(self, registration_id: int) -> Optional[Dict]:
        """Get registration record by ID"""
        query = """SELECT id, student_id, status, submitted_at, processed_at, notes, registrar_id
                   FROM registration_records WHERE id = %s"""
        return self._fetchone(query, (registration_id,))
    
    def get_all(self) -> List[Dict]:
        """Get all registration records with student info"""
        query = """SELECT r.id as registration_id, r.student_id, r.status, 
                          r.submitted_at, r.processed_at, r.notes,
                          s.student_number, s.first_name, s.last_name,
                          COALESCE(s.track, '') as track, COALESCE(s.strand, '') as strand
                   FROM registration_records r
                   LEFT JOIN students s ON s.id = r.student_id
                   ORDER BY r.submitted_at DESC"""
        return self._fetchall(query)
    
    def get_by_student_id(self, student_id: int) -> Optional[Dict]:
        """Get latest registration for a student"""
        query = """SELECT id, status, submitted_at, processed_at, notes 
                   FROM registration_records 
                   WHERE student_id = %s 
                   ORDER BY submitted_at DESC LIMIT 1"""
        return self._fetchone(query, (student_id,))
    
    def update_status(self, registration_id: int, status: str, notes: Optional[str] = None, registrar_id: Optional[int] = None) -> bool:
        """Update registration status"""
        if status not in ['pending', 'complete', 'rejected', 'approved']:
            return False
        
        query = """UPDATE registration_records 
                   SET status = %s, notes = %s, processed_at = NOW(), registrar_id = %s 
                   WHERE id = %s"""
        params = (status, notes, registrar_id, registration_id)
        try:
            self._execute(query, params)
            return True
        except Exception:
            return False
    
    def delete(self, registration_id: int) -> bool:
        """Delete a registration record"""
        query = "DELETE FROM registration_records WHERE id = %s"
        try:
            self._execute(query, (registration_id,))
            return True
        except Exception:
            return False
    
    def get_by_status(self, status: str) -> List[Dict]:
        """Get all registrations with a specific status"""
        query = """SELECT r.id as registration_id, r.student_id, r.status, 
                          r.submitted_at, r.processed_at, r.notes,
                          s.student_number, s.first_name, s.last_name,
                          COALESCE(s.track, '') as track, COALESCE(s.strand, '') as strand
                   FROM registration_records r
                   LEFT JOIN students s ON s.id = r.student_id
                   WHERE r.status = %s
                   ORDER BY r.submitted_at DESC"""
        return self._fetchall(query, (status,))
    
    def get_monthly_registrations(self) -> List[Dict]:
        """Get registration counts grouped by month"""
        query = """SELECT 
                      DATE_FORMAT(submitted_at, '%Y-%m') as month,
                      COUNT(*) as count
                   FROM registration_records
                   GROUP BY DATE_FORMAT(submitted_at, '%Y-%m')
                   ORDER BY month"""
        return self._fetchall(query)
