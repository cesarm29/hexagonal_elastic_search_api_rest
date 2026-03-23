import pytest
from unittest.mock import Mock
from app.domain.entities import Item
from app.application.usecases import ItemService

class TestItemService:
    def setup_method(self):
        self.mock_repo = Mock()
        self.service = ItemService(self.mock_repo)

    def test_save_item(self):
        item = Item(id="1", name="Test Item", description="Description")
        self.service.save_item(item)
        self.mock_repo.save.assert_called_once_with(item)

    def test_search_items(self):
        items = [Item(id="1", name="Item1", description="Desc1")]
        self.mock_repo.search.return_value = items
        result = self.service.search_items("query")
        assert result == items
        self.mock_repo.search.assert_called_once_with("query")