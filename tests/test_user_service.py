import pytest
from unittest.mock import Mock
from app.domain.entities import User
from app.application.usecases import UserService

class TestUserService:
    def setup_method(self):
        self.mock_repo = Mock()
        self.service = UserService(self.mock_repo)

    def test_create_user_success(self):
        self.mock_repo.find_by_email.return_value = None
        result = self.service.create_user("test@example.com", "Test User", "password123")
        assert result.email == "test@example.com"
        assert result.name == "Test User"
        self.mock_repo.save.assert_called_once()

    def test_create_user_email_exists(self):
        self.mock_repo.find_by_email.return_value = User(id="1", email="test@example.com", name="Existing", password_hash="hash")
        with pytest.raises(ValueError, match="Email already exists"):
            self.service.create_user("test@example.com", "Test User", "password123")

    def test_authenticate_success(self):
        import bcrypt
        password_hash = bcrypt.hashpw("password123".encode(), bcrypt.gensalt()).decode()
        user = User(id="1", email="test@example.com", name="Test", password_hash=password_hash)
        self.mock_repo.find_by_email.return_value = user
        result = self.service.authenticate("test@example.com", "password123")
        assert result == user

    def test_authenticate_invalid_credentials(self):
        self.mock_repo.find_by_email.return_value = None
        result = self.service.authenticate("test@example.com", "wrong")
        assert result is None

    def test_get_user(self):
        user = User(id="1", email="test@example.com", name="Test", password_hash="hash")
        self.mock_repo.find_by_id.return_value = user
        result = self.service.get_user("1")
        assert result == user

    def test_update_user_success(self):
        user = User(id="1", email="test@example.com", name="Test", password_hash="hash")
        self.mock_repo.find_by_id.return_value = user
        self.mock_repo.find_by_email.return_value = None
        result = self.service.update_user("1", "New Name", "new@example.com")
        assert result.name == "New Name"
        assert result.email == "new@example.com"

    def test_delete_user_success(self):
        user = User(id="1", email="test@example.com", name="Test", password_hash="hash")
        self.mock_repo.find_by_id.return_value = user
        result = self.service.delete_user("1")
        assert result is True
        self.mock_repo.delete.assert_called_once_with("1")

    def test_delete_user_not_found(self):
        self.mock_repo.find_by_id.return_value = None
        result = self.service.delete_user("1")
        assert result is False