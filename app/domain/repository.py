from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Item, User

class ItemRepository(ABC):

    @abstractmethod
    def save(self, item: Item) -> None:
        pass

    @abstractmethod
    def search(self, query: str) -> List[Item]:
        pass

class UserRepository(ABC):

    @abstractmethod
    def save(self, user: User) -> None:
        pass

    @abstractmethod
    def find_by_id(self, user_id: str) -> Optional[User]:
        pass

    @abstractmethod
    def find_by_email(self, email: str) -> Optional[User]:
        pass

    @abstractmethod
    def find_all(self) -> List[User]:
        pass

    @abstractmethod
    def update(self, user: User) -> None:
        pass

    @abstractmethod
    def delete(self, user_id: str) -> None:
        pass
