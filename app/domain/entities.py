from pydantic import BaseModel, EmailStr
from typing import Optional

class Item(BaseModel):
    id: str
    name: str
    description: str

class User(BaseModel):
    id: str
    email: EmailStr
    name: str
    password_hash: str
    created_at: Optional[str] = None

