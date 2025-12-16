"""
Main Controller
Coordinates all other controllers
"""
from shs_registration.db import connection
from shs_registration.models.account_model import AccountModel
from shs_registration.models.student_model import StudentModel
from shs_registration.models.registrar_model import RegistrarModel
from shs_registration.models.admin_model import AdminModel
from shs_registration.models.registration_model import RegistrationModel
from shs_registration.models.document_model import DocumentModel
from shs_registration.models.parent_model import ParentModel
from shs_registration.controllers.auth_controller import AuthController
from shs_registration.controllers.student_controller import StudentController
from shs_registration.controllers.registrar_controller import RegistrarController
from shs_registration.controllers.admin_controller import AdminController
from shs_registration.controllers.registration_controller import RegistrationController
from shs_registration.controllers.document_controller import DocumentController


class MainController:
    """Main controller that coordinates all other controllers"""
    
    def __init__(self):
        # Initialize all models with connection provider
        connection_provider = connection.get_connection
        self.account_model = AccountModel(connection_provider)
        self.student_model = StudentModel(connection_provider)
        self.registrar_model = RegistrarModel(connection_provider)
        self.admin_model = AdminModel(connection_provider)
        self.registration_model = RegistrationModel(connection_provider)
        self.document_model = DocumentModel(connection_provider)
        self.parent_model = ParentModel(connection_provider)
        
        # Initialize controllers
        self.auth_controller = AuthController(self.account_model, self.student_model)
        self.student_controller = StudentController(
            self.account_model, self.student_model, self.parent_model,
            self.registration_model, self.auth_controller
        )
        self.registrar_controller = RegistrarController(
            self.account_model, self.registrar_model, self.auth_controller
        )
        self.admin_controller = AdminController(self.admin_model)
        self.registration_controller = RegistrationController(self.registration_model)
        self.document_controller = DocumentController(self.document_model)

    def test_db(self):
        """Test database connection"""
        ok, msg = connection.test_connection()
        return ok, msg

    # Convenience methods for backward compatibility
    def create_account(self, username: str, password_hash: str, role: str = 'registrar') -> int:
        """Create account (used by smoke tests)"""
        return self.account_model.create(username, password_hash, role)

    def get_account(self, account_id: int):
        """Get account by ID"""
        return self.account_model.get_by_id(account_id)
