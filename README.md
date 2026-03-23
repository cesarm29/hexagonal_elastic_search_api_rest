# hexagonal_elastic_search_api_rest

Microservicio Python FastAPI con búsqueda en Elasticsearch y arquitectura hexagonal + CRUD de usuarios con JWT.

Servicios:
- API REST en `app/main.py`
- Elasticsearch (desde Docker Compose)

## Ejecutar

```sh
cd C:\test\hexagonal_elastic_search_api_rest
docker-compose up --build
```

## Tests

```sh
pip install -r requirements.txt
pytest tests/
```

## Endpoints

### Health
- `GET /health`

### Usuarios (CRUD con JWT)
- `POST /users` - Crear usuario (body: email, name, password)
- `POST /login` - Login (body: email, password) -> access_token
- `GET /users/me` - Usuario actual (Authorization: Bearer <token>)
- `GET /users` - Todos los usuarios (Authorization: Bearer <token>)
- `PUT /users/{user_id}` - Actualizar usuario (Authorization: Bearer <token>, solo propio)
- `DELETE /users/{user_id}` - Eliminar usuario (Authorization: Bearer <token>, solo propio)

### Items (con JWT)
- `POST /item` - Crear item (Authorization: Bearer <token>)
- `GET /search?q=...` - Buscar items (Authorization: Bearer <token>)

## Ejemplos cURL

Crear usuario:
```bash
curl -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"email":"user@example.com","name":"User","password":"pass123"}'
```

Login:
```bash
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"email":"user@example.com","password":"pass123"}'
```

Buscar items (con token):
```bash
curl -X GET "http://localhost:8000/search?q=test" -H "Authorization: Bearer <token>"
```

### Health
- `GET /health`

### Usuarios (CRUD con JWT)
- `POST /users` - Crear usuario (body: email, name, password)
- `POST /login` - Login (body: email, password) -> access_token
- `GET /users/me` - Usuario actual (Authorization: Bearer <token>)
- `GET /users` - Todos los usuarios (Authorization: Bearer <token>)
- `PUT /users/{user_id}` - Actualizar usuario (Authorization: Bearer <token>, solo propio)
- `DELETE /users/{user_id}` - Eliminar usuario (Authorization: Bearer <token>, solo propio)

### Items (con JWT)
- `POST /item` - Crear item (Authorization: Bearer <token>)
- `GET /search?q=...` - Buscar items (Authorization: Bearer <token>)

## Ejemplos cURL

Crear usuario:
```bash
curl -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"email":"user@example.com","name":"User","password":"pass123"}'
```

Login:
```bash
curl -X POST http://localhost:8000/login -H "Content-Type: application/json" -d '{"email":"user@example.com","password":"pass123"}'
```

Buscar items (con token):
```bash
curl -X GET "http://localhost:8000/search?q=test" -H "Authorization: Bearer <token>"
```
