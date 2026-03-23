import pytest
from unittest.mock import Mock, patch
from app.infrastructure.elasticsearch_repository import ElasticsearchUserRepository
from app.domain.entities import User

class TestElasticsearchUserRepository:
    def setup_method(self):
        self.mock_es = Mock()
        self.repo = ElasticsearchUserRepository(self.mock_es)

    def test_save(self):
        user = User(id="1", email="test@example.com", name="Test", password_hash="hash", created_at="2023-01-01")
        self.repo.save(user)
        self.mock_es.index.assert_called_once_with(index="users", id="1", document=user.dict())

    def test_find_by_id_success(self):
        mock_response = {"_source": {"id": "1", "email": "test@example.com", "name": "Test", "password_hash": "hash", "created_at": "2023-01-01"}}
        self.mock_es.get.return_value = mock_response
        result = self.repo.find_by_id("1")
        assert result.id == "1"
        assert result.email == "test@example.com"

    def test_find_by_id_not_found(self):
        self.mock_es.get.side_effect = Exception("Not found")
        result = self.repo.find_by_id("1")
        assert result is None

    def test_find_by_email_success(self):
        mock_response = {"hits": {"hits": [{"_source": {"id": "1", "email": "test@example.com", "name": "Test", "password_hash": "hash", "created_at": "2023-01-01"}}]}}
        self.mock_es.search.return_value = mock_response
        result = self.repo.find_by_email("test@example.com")
        assert result.email == "test@example.com"

    def test_find_by_email_not_found(self):
        self.mock_es.search.return_value = {"hits": {"hits": []}}
        result = self.repo.find_by_email("test@example.com")
        assert result is None

    def test_find_all(self):
        mock_response = {"hits": {"hits": [{"_source": {"id": "1", "email": "test@example.com", "name": "Test", "password_hash": "hash", "created_at": "2023-01-01"}}]}}
        self.mock_es.search.return_value = mock_response
        result = self.repo.find_all()
        assert len(result) == 1
        assert result[0].id == "1"

    def test_update(self):
        user = User(id="1", email="test@example.com", name="Test", password_hash="hash", created_at="2023-01-01")
        self.repo.update(user)
        self.mock_es.index.assert_called_once_with(index="users", id="1", document=user.dict())

    def test_delete(self):
        self.repo.delete("1")
        self.mock_es.delete.assert_called_once_with(index="users", id="1")