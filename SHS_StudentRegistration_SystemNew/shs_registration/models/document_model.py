"""
Document Model
Handles document-related database operations
"""
from typing import Dict, List, Optional
from shs_registration.models.base_model import BaseModel


class DocumentModel(BaseModel):
    """Model for document-related database operations"""
    
    def create(self, student_id: int, doc_type: str, file_path: str) -> int:
        """Create a new document record"""
        query = "INSERT INTO documents (student_id, doc_type, file_path) VALUES (%s, %s, %s)"
        params = (student_id, doc_type, file_path)
        return self._execute(query, params)
    
    def get_by_id(self, document_id: int) -> Optional[Dict]:
        """Get document record by ID"""
        query = "SELECT id, student_id, doc_type, file_path, uploaded_at FROM documents WHERE id = %s"
        return self._fetchone(query, (document_id,))
    
    def get_by_student_id(self, student_id: int) -> List[Dict]:
        """Get all documents for a student"""
        query = """SELECT id, doc_type, file_path, uploaded_at 
                   FROM documents 
                   WHERE student_id = %s 
                   ORDER BY uploaded_at DESC"""
        return self._fetchall(query, (student_id,))
    
    def get_by_type(self, student_id: int, doc_type: str) -> List[Dict]:
        """Get documents of a specific type for a student"""
        query = """SELECT id, doc_type, file_path, uploaded_at 
                   FROM documents 
                   WHERE student_id = %s AND doc_type = %s 
                   ORDER BY uploaded_at DESC"""
        return self._fetchall(query, (student_id, doc_type))
    
    def delete(self, document_id: int) -> bool:
        """Delete a document record"""
        query = "DELETE FROM documents WHERE id = %s"
        try:
            self._execute(query, (document_id,))
            return True
        except Exception:
            return False
    
    def delete_by_student_id(self, student_id: int) -> bool:
        """Delete all documents for a student"""
        query = "DELETE FROM documents WHERE student_id = %s"
        try:
            self._execute(query, (student_id,))
            return True
        except Exception:
            return False
