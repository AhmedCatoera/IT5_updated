"""
Student Model
Handles student-related database operations
"""
from typing import Optional, Dict, List
from shs_registration.models.base_model import BaseModel


class StudentModel(BaseModel):
    """Model for student-related database operations"""
    
    def create(self, student_data: Dict, account_id: int, parent_id: Optional[int] = None) -> int:
        """Create a new student record"""
        query = """INSERT INTO students 
                   (student_number, first_name, last_name, middle_name, suffix, dob, gender,
                    grade_level, parent_id, account_id, track, strand, email, phone, address)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        params = (
            student_data.get('LRN', '').strip(),
            student_data.get('FirstName', '').strip(),
            student_data.get('LastName', '').strip(),
            student_data.get('MiddleName', '').strip() or None,
            student_data.get('Suffix', '').strip() or None,
            student_data.get('Birthdate'),
            student_data.get('Gender'),
            student_data.get('GradeLevel'),
            parent_id,
            account_id,
            student_data.get('Track', ''),
            student_data.get('Strand', ''),
            student_data.get('Email', '').strip() or None,
            student_data.get('Contact', '').strip() or None,
            student_data.get('Address', '').strip() or None
        )
        return self._execute(query, params)
    
    def get_by_id(self, student_id: int) -> Optional[Dict]:
        """Get student record by ID"""
        query = """SELECT id, student_number, first_name, last_name, middle_name, suffix,
                          dob, gender, grade_level, 
                          COALESCE(track, '') as track, COALESCE(strand, '') as strand,
                          COALESCE(email, '') as email, COALESCE(phone, '') as phone,
                          COALESCE(address, '') as address, account_id, parent_id
                   FROM students WHERE id = %s"""
        return self._fetchone(query, (student_id,))
    
    def get_by_account_id(self, account_id: int) -> Optional[Dict]:
        """Get student record by account ID"""
        query = """SELECT id, student_number, first_name, last_name, middle_name, suffix,
                          dob, gender, grade_level,
                          COALESCE(track, '') as track, COALESCE(strand, '') as strand,
                          COALESCE(email, '') as email, COALESCE(phone, '') as phone,
                          COALESCE(address, '') as address, account_id, parent_id
                   FROM students WHERE account_id = %s LIMIT 1"""
        return self._fetchone(query, (account_id,))
    
    def get_by_student_number(self, student_number: str) -> Optional[Dict]:
        """Get student record by student number (LRN)"""
        query = "SELECT id FROM students WHERE student_number = %s"
        return self._fetchone(query, (student_number,))
    
    def update(self, student_id: int, student_data: Dict) -> bool:
        """Update student record"""
        query = """UPDATE students SET 
                   first_name = %s, last_name = %s, middle_name = %s, suffix = %s,
                   dob = %s, gender = %s, grade_level = %s,
                   track = %s, strand = %s, email = %s, phone = %s, address = %s
                   WHERE id = %s"""
        params = (
            student_data.get('FirstName', '').strip(),
            student_data.get('LastName', '').strip(),
            student_data.get('MiddleName', '').strip() or None,
            student_data.get('Suffix', '').strip() or None,
            student_data.get('Birthdate'),
            student_data.get('Gender'),
            student_data.get('GradeLevel'),
            student_data.get('Track', ''),
            student_data.get('Strand', ''),
            student_data.get('Email', '').strip() or None,
            student_data.get('Contact', '').strip() or None,
            student_data.get('Address', '').strip() or None,
            student_id
        )
        try:
            self._execute(query, params)
            return True
        except Exception:
            return False
    
    def delete(self, student_id: int) -> bool:
        """Delete student record"""
        query = "DELETE FROM students WHERE id = %s"
        try:
            self._execute(query, (student_id,))
            return True
        except Exception:
            return False
    
    def get_all(self) -> List[Dict]:
        """Get all students"""
        query = """SELECT id, student_number, first_name, last_name, middle_name, suffix,
                          dob, gender, grade_level,
                          COALESCE(track, '') as track, COALESCE(strand, '') as strand,
                          COALESCE(email, '') as email, COALESCE(phone, '') as phone,
                          COALESCE(address, '') as address, account_id
                   FROM students ORDER BY last_name, first_name"""
        return self._fetchall(query)
