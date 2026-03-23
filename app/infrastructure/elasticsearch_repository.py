from typing import List, Optional
from elasticsearch import Elasticsearch
from ..domain.entities import Item, User
from ..domain.repository import ItemRepository, UserRepository

class ElasticsearchItemRepository(ItemRepository):
    def __init__(self, es: Elasticsearch):
        self.es = es
        self.index = "items"

    def save(self, item: Item) -> None:
        self.es.index(index=self.index, id=item.id, document=item.dict())

    def search(self, query: str) -> List[Item]:
        resp = self.es.search(index=self.index, query={"multi_match": {"query": query, "fields": ["name", "description"]}})
        hits = [hit["_source"] for hit in resp.get("hits", {}).get("hits", [])]
        return [Item(**it) for it in hits]

class ElasticsearchUserRepository(UserRepository):
    def __init__(self, es: Elasticsearch):
        self.es = es
        self.index = "users"

    def save(self, user: User) -> None:
        self.es.index(index=self.index, id=user.id, document=user.dict())

    def find_by_id(self, user_id: str) -> Optional[User]:
        try:
            resp = self.es.get(index=self.index, id=user_id)
            return User(**resp["_source"])
        except:
            return None

    def find_by_email(self, email: str) -> Optional[User]:
        resp = self.es.search(index=self.index, query={"term": {"email": email}})
        hits = resp.get("hits", {}).get("hits", [])
        if hits:
            return User(**hits[0]["_source"])
        return None

    def find_all(self) -> List[User]:
        resp = self.es.search(index=self.index, query={"match_all": {}}, size=1000)
        hits = [hit["_source"] for hit in resp.get("hits", {}).get("hits", [])]
        return [User(**it) for it in hits]

    def update(self, user: User) -> None:
        self.es.index(index=self.index, id=user.id, document=user.dict())

    def delete(self, user_id: str) -> None:
        self.es.delete(index=self.index, id=user_id)
