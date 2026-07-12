# FastAPI Quick Reference & Cheatsheet

**For quick lookups while learning FastAPI**

---

## Installation & Setup

```bash
# Create virtual environment
python -m venv venv

# Activate environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install FastAPI and Uvicorn
pip install fastapi uvicorn[standard]

# Install SQLAlchemy for database
pip install sqlalchemy

# Install Pydantic
pip install pydantic

# Install Alembic for migrations
pip install alembic

# Install authentication tools
pip install python-jose[cryptography]
pip install passlib[bcrypt]
pip install python-multipart

# Generate requirements.txt
pip freeze > requirements.txt
```

---

## Basic FastAPI Application

### Minimal App
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

# Run: uvicorn main:app --reload
```

### App with Metadata
```python
from fastapi import FastAPI

app = FastAPI(
    title="My API",
    description="API description",
    version="1.0.0",
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc",    # ReDoc
    openapi_url="/openapi.json"
)
```

---

## Path Operations (Routes)

### GET Request
```python
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}
```

### POST Request
```python
@app.post("/items/")
async def create_item(item):
    return {"created": item}
```

### PUT Request
```python
@app.put("/items/{item_id}")
async def update_item(item_id: int, item):
    return {"item_id": item_id, "updated": item}
```

### DELETE Request
```python
@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    return {"deleted": item_id}
```

### PATCH Request
```python
@app.patch("/items/{item_id}")
async def partial_update(item_id: int, item):
    return {"item_id": item_id, "partial_update": item}
```

---

## Parameters

### Path Parameters
```python
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}
```

### Query Parameters
```python
@app.get("/items/")
async def read_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

# URL: /items/?skip=0&limit=10
```

### Request Body

```python
from validations import BaseModel


class Item(BaseModel):
    name: str
    description: str = None
    price: float


@app.post("/items/")
async def create_item(item: Item):
    return item
```

### Multiple Bodies
```python
@app.post("/items/")
async def create_item(item: Item, user: User):
    return {"item": item, "user": user}
```

### Body with Singular Values
```python
@app.post("/offers/")
async def create_offer(item: Item, quantity: int):
    return {"item": item, "quantity": quantity}
```

### Headers
```python
from fastapi import Header

@app.get("/items/")
async def read_items(x_token: str = Header(...)):
    return {"x_token": x_token}
```

### Cookies
```python
from fastapi import Cookie

@app.get("/items/")
async def read_items(cookie_id: str = Cookie(...)):
    return {"cookie_id": cookie_id}
```

---

## Request & Response Models

### Basic Pydantic Model

```python
from validations import BaseModel


class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None
```

### Model with Validation

```python
from validations import BaseModel, Field


class Item(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    price: float = Field(..., gt=0)
    tax: float = None
```

### Nested Models
```python
class Image(BaseModel):
    url: str
    name: str

class Item(BaseModel):
    name: str
    image: Image
```

### Model with List
```python
class Item(BaseModel):
    name: str
    tags: list[str] = []
```

### Model with Custom Validators

```python
from validations import validator


class User(BaseModel):
    username: str
    email: str

    @validator('username')
    def username_alphanumeric(cls, v):
        assert v.isalnum(), 'must be alphanumeric'
        return v
```

### Response Model
```python
@app.post("/items/", response_model=Item)
async def create_item(item: Item):
    return item

# Multiple status codes
@app.post("/items/", responses={201: {"description": "Item created"}})
async def create_item(item: Item):
    return item
```

---

## Status Codes

### Standard Status Codes
```python
from fastapi import status

@app.post("/items/", status_code=status.HTTP_201_CREATED)
async def create_item(item: Item):
    return item

@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(item_id: int):
    pass
```

---

## Error Handling

### HTTPException
```python
from fastapi import HTTPException, status

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    if item_id == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    return {"item_id": item_id}
```

### Custom Exception Handler
```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

class CustomException(Exception):
    def __init__(self, name: str):
        self.name = name

app = FastAPI()

@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return JSONResponse(
        status_code=400,
        content={"message": f"Error: {exc.name}"}
    )
```

---

## Dependency Injection

### Basic Dependency
```python
def common_parameters(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

@app.get("/items/")
async def read_items(commons: dict = Depends(common_parameters)):
    return commons
```

### Dependency with Database
```python
from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/items/")
async def read_items(db: Session = Depends(get_db)):
    items = db.query(Item).all()
    return items
```

### Nested Dependencies
```python
async def verify_token(token: str):
    if token != "secret":
        raise HTTPException(status_code=401)
    return token

async def get_current_user_api(token: str = Depends(verify_token)):
    return {"user": "john", "token": token}

@app.get("/users/me")
async def read_user(current_user: dict = Depends(get_current_user_api)):
    return current_user
```

---

## Security & Authentication

### API Key
```python
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

@app.get("/items/")
async def read_items(api_key: str = Depends(api_key_header)):
    if api_key != "my-secret-key":
        raise HTTPException(status_code=403)
    return []
```

### Bearer Token
```python
from fastapi.security import HTTPBearer, HTTPAuthCredentials

security = HTTPBearer()

@app.get("/items/")
async def read_items(credentials: HTTPAuthCredentials = Depends(security)):
    token = credentials.credentials
    return {"token": token}
```

### OAuth2 with Password
```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    return {"access_token": "token123", "token_type": "bearer"}

@app.get("/users/me")
async def read_users_me(token: str = Depends(oauth2_scheme)):
    return {"token": token}
```

### JWT Token
```python
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"])

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=401)
```

---

## Database Integration

### SQLAlchemy Setup
```python
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite only
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    name = Column(String)

Base.metadata.create_all(bind=engine)
```

### Database Operations
```python
# Create
@app.post("/users/")
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(email=user.email, name=user.name)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Read
@app.get("/users/{user_id}")
async def read_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(User).filter(User.id == user_id).first()

# Update
@app.put("/users/{user_id}")
async def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    db_user.email = user.email
    db_user.name = user.name
    db.commit()
    db.refresh(db_user)
    return db_user

# Delete
@app.delete("/users/{user_id}")
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    db.delete(db_user)
    db.commit()
    return {"deleted": True}
```

---

## File Uploads

### Single File
```python
from fastapi import File, UploadFile

@app.post("/uploadfile/")
async def upload_file(file: UploadFile = File(...)):
    return {"filename": file.filename}
```

### Multiple Files
```python
@app.post("/uploadfiles/")
async def upload_files(files: list[UploadFile] = File(...)):
    return {"filenames": [file.filename for file in files]}
```

### File with Other Parameters
```python
@app.post("/upload/")
async def upload(file: UploadFile = File(...), description: str = ""):
    return {"filename": file.filename, "description": description}
```

---

## CORS

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ["http://localhost", "https://example.com"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## WebSockets

### Basic WebSocket
```python
from fastapi import WebSocket

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except Exception as e:
        await websocket.close()
```

### WebSocket with Multiple Clients
```python
from fastapi import WebSocketDisconnect

class ConnectionManager:
    def __init__(self):
        self.active_connections = []
    
    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)
    
    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: int):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"Client #{client_id}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
```

---

## Background Tasks

```python
from fastapi import BackgroundTasks

def write_log(message: str):
    with open("log.txt", mode="a") as log:
        log.write(message)

@app.post("/send-notification/")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(write_log, f"Notification sent to {email}")
    return {"message": "Notification sent"}
```

---

## Middleware

```python
from fastapi.middleware import Middleware
from fastapi.middleware.base import BaseHTTPMiddleware

class AddProcessTimeHeader(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        import time
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        return response

app.add_middleware(AddProcessTimeHeader)
```

---

## Testing

### Test Client
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_item():
    response = client.post("/items/", json={"name": "Item 1", "price": 10.0})
    assert response.status_code == 200
    assert response.json()["name"] == "Item 1"
```

### With Database
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)
```

### Pytest with Fixtures
```python
import pytest
from fastapi.testclient import TestClient

@pytest.fixture
def client():
    return TestClient(app)

def test_read_items(client):
    response = client.get("/items/")
    assert response.status_code == 200
```

---

## Async/Await

### Async Endpoint
```python
import asyncio

@app.get("/items/")
async def read_items():
    await asyncio.sleep(1)
    return [{"name": "Item 1"}]
```

### Running Tasks in Parallel
```python
async def task1():
    await asyncio.sleep(1)
    return "Result 1"

async def task2():
    await asyncio.sleep(1)
    return "Result 2"

@app.get("/")
async def main():
    results = await asyncio.gather(task1(), task2())
    return {"results": results}
```

---

## Common Response Models

### List Response
```python
@app.get("/items/", response_model=list[Item])
async def list_items(db: Session = Depends(get_db)):
    return db.query(Item).all()
```

### Paginated Response
```python
class PaginatedResponse(BaseModel):
    items: list[Item]
    total: int
    skip: int
    limit: int

@app.get("/items/", response_model=PaginatedResponse)
async def list_items(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    items = db.query(Item).offset(skip).limit(limit).all()
    total = db.query(Item).count()
    return {"items": items, "total": total, "skip": skip, "limit": limit}
```

---

## Environment Variables

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "My API"
    database_url: str
    secret_key: str
    
    class Config:
        env_file = ".env"

settings = Settings()
```

### .env file
```
APP_NAME="My API"
DATABASE_URL="sqlite:///./test.db"
SECRET_KEY="your-secret-key"
```

---

## Running the App

### Development
```bash
uvicorn main:app --reload
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
# Or with gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

### Docker
```dockerfile
FROM python:3.10

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

## Useful Links

- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **Pydantic:** https://docs.pydantic.dev/
- **SQLAlchemy:** https://docs.sqlalchemy.org/
- **Uvicorn:** https://www.uvicorn.org/
- **Starlette:** https://www.starlette.io/

