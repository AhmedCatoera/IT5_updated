"""
Document Controller
Handles document-related business logic
"""
from typing import Dict, List, Optional, Tuple
from shs_registration.models.document_model import DocumentModel


class DocumentController:
    """Controller for document-related operations"""
    
    def __init__(self, document_model: DocumentModel):
        self.document_model = document_model
    
    def save_document(self, student_id: int, doc_type: str, file_path: str) -> Tuple[bool, str]:
        """Save document record"""
        try:
            self.document_model.create(student_id, doc_type, file_path)
            return True, "Document saved"
        except Exception as e:
            return False, str(e)
    
    def get_document_by_id(self, document_id: int) -> Optional[Dict]:
        """Get document record by ID"""
        return self.document_model.get_by_id(document_id)
    
    def get_documents_by_student_id(self, student_id: int) -> List[Dict]:
        """Get all documents for a student"""
        return self.document_model.get_by_student_id(student_id)
    
    def get_documents_by_type(self, student_id: int, doc_type: str) -> List[Dict]:
        """Get documents of a specific type for a student"""
        return self.document_model.get_by_type(student_id, doc_type)
    
    def delete_document(self, document_id: int) -> Tuple[bool, str]:
        """Delete a document record"""
        try:
            success = self.document_model.delete(document_id)
            if success:
                return True, "Document deleted"
            else:
                return False, "Failed to delete document"
        except Exception as e:
            return False, str(e)
    
    def delete_documents_by_student_id(self, student_id: int) -> Tuple[bool, str]:
        """Delete all documents for a student"""
        try:
            success = self.document_model.delete_by_student_id(student_id)
            if success:
                return True, "Documents deleted"
            else:
                return False, "Failed to delete documents"
        except Exception as e:
            return False, str(e)
