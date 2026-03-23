from typing import List, Optional
import bcrypt
from datetime import datetime
from ..domain.entities import Item, User
from ..domain.repository import ItemRepository, UserRepository

class ItemService:
    def __init__(self, repository: ItemRepository):
        self.repository = repository

    def save_item(self, item: Item) -> None:
        self.repository.save(item)

    def search_items(self, q: str) -> List[Item]:
        return self.repository.search(q)

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, email: str, name: str, password: str) -> User:
        if self.repository.find_by_email(email):
            raise ValueError("Email already exists")
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        user = User(id=str(datetime.utcnow().timestamp()), email=email, name=name, password_hash=password_hash, created_at=datetime.utcnow().isoformat())
        self.repository.save(user)
        return user

    def authenticate(self, email: str, password: str) -> Optional[User]:
        user = self.repository.find_by_email(email)
        if user and bcrypt.checkpw(password.encode('utf-8'), user.password_hash.encode('utf-8')):
            return user
        return None

    def get_user(self, user_id: str) -> Optional[User]:
        return self.repository.find_by_id(user_id)

    def get_all_users(self) -> List[User]:
        return self.repository.find_all()

    def update_user(self, user_id: str, name: str, email: str) -> Optional[User]:
        user = self.repository.find_by_id(user_id)
        if not user:
            return None
        if email != user.email and self.repository.find_by_email(email):
            raise ValueError("Email already exists")
        user.name = name
        user.email = email
        self.repository.update(user)
        return user

    def delete_user(self, user_id: str) -> bool:
        user = self.repository.find_by_id(user_id)
        if not user:
            return False
        self.repository.delete(user_id)
        return True
