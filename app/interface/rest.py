from fastapi import FastAPI, HTTPException, Depends
from fastapi_jwt_auth import AuthJWT
from fastapi_jwt_auth.exceptions import AuthJWTException
from pydantic import BaseModel
from elasticsearch import Elasticsearch

from ..application.usecases import ItemService, UserService
from ..infrastructure.elasticsearch_repository import ElasticsearchItemRepository, ElasticsearchUserRepository
from ..domain.entities import Item, User

app = FastAPI()

es = Elasticsearch(["http://elastic:9200"])
item_repository = ElasticsearchItemRepository(es)
user_repository = ElasticsearchUserRepository(es)
item_service = ItemService(item_repository)
user_service = UserService(user_repository)

class Settings(BaseModel):
    authjwt_secret_key: str = "your-secret-key"

@AuthJWT.load_config
def get_config():
    return Settings()

@app.exception_handler(AuthJWTException)
def authjwt_exception_handler(request, exc):
    return {"detail": exc.message}, exc.status_code

class UserCreate(BaseModel):
    email: str
    name: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserUpdate(BaseModel):
    name: str
    email: str

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.post("/users")
async def create_user(user: UserCreate):
    try:
        new_user = user_service.create_user(user.email, user.name, user.password)
        return {"id": new_user.id, "email": new_user.email, "name": new_user.name}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/login")
async def login(user: UserLogin, Authorize: AuthJWT = Depends()):
    auth_user = user_service.authenticate(user.email, user.password)
    if not auth_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token = Authorize.create_access_token(subject=auth_user.id)
    return {"access_token": access_token}

@app.get("/users/me", response_model=User)
async def get_current_user(Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    user_id = Authorize.get_jwt_subject()
    user = user_service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.get("/users")
async def get_users(Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    users = user_service.get_all_users()
    return [{"id": u.id, "email": u.email, "name": u.name} for u in users]

@app.put("/users/{user_id}")
async def update_user(user_id: str, user_update: UserUpdate, Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user_id = Authorize.get_jwt_subject()
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    try:
        updated_user = user_service.update_user(user_id, user_update.name, user_update.email)
        if not updated_user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"id": updated_user.id, "email": updated_user.email, "name": updated_user.name}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/users/{user_id}")
async def delete_user(user_id: str, Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    current_user_id = Authorize.get_jwt_subject()
    if current_user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    if not user_service.delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "User deleted"}

@app.post("/item")
async def create_item(item: Item, Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    item_service.save_item(item)
    return {"result": "created", "id": item.id}

@app.get("/search")
async def search(q: str, Authorize: AuthJWT = Depends()):
    Authorize.jwt_required()
    if not q:
        raise HTTPException(status_code=400, detail="Query parameter q es requerido")
    hits = item_service.search_items(q)
    return {"query": q, "results": [hit.dict() for hit in hits]}
