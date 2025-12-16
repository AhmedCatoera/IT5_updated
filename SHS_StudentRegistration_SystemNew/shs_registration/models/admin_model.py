"""
Admin Model
Handles admin-related database operations and reports
"""
from typing import Dict, List
from shs_registration.models.base_model import BaseModel


class AdminModel(BaseModel):
    """Model for admin-related database operations and reports"""
    
    def get_registration_report(self) -> Dict:
        """Get total student registration report"""
        try:
            # Total registrations
            query = "SELECT COUNT(*) as total FROM registration_records"
            total_row = self._fetchone(query)
            total_reg = total_row.get('total', 0) if total_row else 0
            
            # Unique students
            query = "SELECT COUNT(DISTINCT student_id) as total FROM registration_records"
            unique_row = self._fetchone(query)
            unique_students = unique_row.get('total', 0) if unique_row else 0
            
            # Status counts
            query = "SELECT COUNT(*) as total FROM registration_records WHERE status = 'pending'"
            pending_row = self._fetchone(query)
            pending = pending_row.get('total', 0) if pending_row else 0
            
            query = "SELECT COUNT(*) as total FROM registration_records WHERE status = 'complete' OR status = 'approved'"
            approved_row = self._fetchone(query)
            approved = approved_row.get('total', 0) if approved_row else 0
            
            query = "SELECT COUNT(*) as total FROM registration_records WHERE status = 'rejected'"
            rejected_row = self._fetchone(query)
            rejected = rejected_row.get('total', 0) if rejected_row else 0
            
            return {
                'total_registrations': total_reg,
                'unique_students': unique_students,
                'pending_count': pending,
                'approved_count': approved,
                'rejected_count': rejected
            }
        except Exception:
            return {
                'total_registrations': 0,
                'unique_students': 0,
                'pending_count': 0,
                'approved_count': 0,
                'rejected_count': 0
            }
    
    def get_registration_status_report(self) -> List[Dict]:
        """Get registration status breakdown"""
        try:
            query = """SELECT status as RegistrationStatus, COUNT(*) as count, 
                              MIN(submitted_at) as earliest_date, MAX(submitted_at) as latest_date
                       FROM registration_records 
                       GROUP BY status"""
            rows = self._fetchall(query)
            return [
                {
                    'RegistrationStatus': row.get('RegistrationStatus'),
                    'count': row.get('count', 0),
                    'earliest_date': row.get('earliest_date'),
                    'latest_date': row.get('latest_date')
                }
                for row in rows
            ]
        except Exception:
            return []
    
    def get_students_per_grade_level(self) -> List[Dict]:
        """Get student count per grade level"""
        try:
            query = """SELECT s.grade_level, COUNT(*) as student_count,
                             (SELECT COUNT(*) FROM registration_records r 
                              JOIN students s2 ON s2.id = r.student_id 
                              WHERE s2.grade_level = s.grade_level) as registration_count
                      FROM students s 
                      GROUP BY s.grade_level"""
            rows = self._fetchall(query)
            return [
                {
                    'grade_level': row.get('grade_level'),
                    'student_count': row.get('student_count', 0),
                    'registration_count': row.get('registration_count', 0)
                }
                for row in rows
            ]
        except Exception:
            return []
    
    def get_students_per_track_strand(self) -> List[Dict]:
        """Get student count per track and strand"""
        try:
            query = """SELECT COALESCE(track, '') as track, COALESCE(strand, '') as strand,
                             COUNT(*) as student_count,
                             (SELECT COUNT(*) FROM registration_records r 
                              JOIN students s2 ON s2.id = r.student_id 
                              WHERE COALESCE(s2.track, '') = COALESCE(s.track, '') 
                              AND COALESCE(s2.strand, '') = COALESCE(s.strand, '')) as registration_count
                      FROM students s 
                      GROUP BY track, strand"""
            rows = self._fetchall(query)
            return [
                {
                    'track': row.get('track'),
                    'strand': row.get('strand'),
                    'student_count': row.get('student_count', 0),
                    'registration_count': row.get('registration_count', 0)
                }
                for row in rows
            ]
        except Exception:
            return []
    
    def get_document_submission_report(self) -> Dict:
        """Get document submission report"""
        try:
            # Total documents
            query = "SELECT COUNT(*) as total FROM documents"
            total_row = self._fetchone(query)
            total_docs = total_row.get('total', 0) if total_row else 0
            
            # Students with documents
            query = "SELECT COUNT(DISTINCT student_id) as total FROM documents"
            students_row = self._fetchone(query)
            students_with_docs = students_row.get('total', 0) if students_row else 0
            
            # Total registrations
            query = "SELECT COUNT(*) as total FROM registration_records"
            reg_row = self._fetchone(query)
            total_regs = reg_row.get('total', 0) if reg_row else 0
            
            # Documents by type
            query = "SELECT doc_type as DocumentType, COUNT(*) as count FROM documents GROUP BY doc_type"
            docs_rows = self._fetchall(query)
            docs_by_type = [
                {
                    'DocumentType': row.get('DocumentType'),
                    'count': row.get('count', 0)
                }
                for row in docs_rows
            ]
            
            return {
                'total_documents': total_docs,
                'complete_registrations': students_with_docs,
                'incomplete_registrations': max(0, total_regs - students_with_docs),
                'total_registrations': total_regs,
                'documents_by_type': docs_by_type
            }
        except Exception:
            return {
                'total_documents': 0,
                'complete_registrations': 0,
                'incomplete_registrations': 0,
                'total_registrations': 0,
                'documents_by_type': []
            }
    
    def get_registrar_activity_report(self) -> List[Dict]:
        """Get registrar activity report"""
        try:
            query = """SELECT reg.id, reg.full_name, reg.email,
                             COUNT(rr.id) as reviews_count,
                             SUM(CASE WHEN rr.status = 'complete' THEN 1 ELSE 0 END) as approved_count,
                             SUM(CASE WHEN rr.status = 'rejected' THEN 1 ELSE 0 END) as rejected_count,
                             MIN(rr.processed_at) as first_review,
                             MAX(rr.processed_at) as last_review
                      FROM registrars reg
                      LEFT JOIN registration_records rr ON rr.registrar_id = reg.id
                      GROUP BY reg.id, reg.full_name, reg.email"""
            rows = self._fetchall(query)
            
            results = []
            for row in rows:
                name = row.get('full_name', '') or ''
                parts = name.split()
                first = parts[0] if parts else ''
                last = ' '.join(parts[1:]) if len(parts) > 1 else ''
                
                results.append({
                    'FirstName': first,
                    'LastName': last,
                    'Email': row.get('email', ''),
                    'reviews_count': row.get('reviews_count', 0) or 0,
                    'approved_count': row.get('approved_count', 0) or 0,
                    'rejected_count': row.get('rejected_count', 0) or 0,
                    'first_review': row.get('first_review'),
                    'last_review': row.get('last_review')
                })
            return results
        except Exception:
            return []
