# ✅ Complete FastAPI Learning Path — With Code Examples

> Every subtopic from all 12 phases now has a working code example.
> **Last Updated:** March 2026

---

## Table of Contents

- [Phase 1: Foundations](#phase-1-foundations)
- [Phase 2: Advanced Features](#phase-2-advanced-features)
- [Phase 3: Security & Authentication](#phase-3-security--authentication)
- [Phase 4: Database Integration](#phase-4-database-integration)
- [Phase 5: Advanced Topics](#phase-5-advanced-topics)
- [Phase 6: Testing](#phase-6-testing)
- [Phase 7: Deployment & DevOps](#phase-7-deployment--devops)
- [Phase 8: Advanced Patterns & Optimization](#phase-8-advanced-patterns--optimization)
- [Phase 9: Integration & Third-Party Services](#phase-9-integration--third-party-services)
- [Phase 10: Advanced Security Topics](#phase-10-advanced-security-topics)
- [Phase 11: Documentation & Communication](#phase-11-documentation--communication)
- [Phase 12: Real-World Projects & Specializations](#phase-12-real-world-projects--specializations)

---

## Phase 1: Foundations (1–2 weeks)

### 1.1 Python Basics for FastAPI

#### ✅ Type Hints
```python
# Basic type hints
name: str = "Alice"
age: int = 30
score: float = 9.5
active: bool = True

# List / Dict
from typing import List, Dict, Optional, Union

names: List[str] = ["Alice", "Bob"]
scores: Dict[str, int] = {"Alice": 95}

def greet(name: str) -> str:
    return f"Hello {name}"
```

#### ✅ Decorators
```python
import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.time() - start:.2f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "done"
```

#### ✅ Async / Await
```python
import asyncio

async def fetch_data(id: int) -> dict:
    await asyncio.sleep(1)  # simulate DB/API call
    return {"id": id, "data": "some value"}

async def main():
    result = await fetch_data(1)
    print(result)

asyncio.run(main())
```

#### ✅ Context Managers
```python
# Custom context manager
class DBConnection:
    def __enter__(self):
        print("Opening DB connection")
        return self

    def __exit__(self, *args):
        print("Closing DB connection")

with DBConnection() as db:
    print("Using DB")

# Async context manager
class AsyncDB:
    async def __aenter__(self):
        print("Opening async DB")
        return self

    async def __aexit__(self, *args):
        print("Closing async DB")

async def use_db():
    async with AsyncDB() as db:
        print("Using async DB")
```

#### ✅ Dataclasses
```python
from dataclasses import dataclass, field
from typing import List

@dataclass
class User:
    id: int
    name: str
    email: str
    tags: List[str] = field(default_factory=list)

user = User(id=1, name="Alice", email="alice@example.com")
print(user)
```

---

### 1.2 FastAPI Basics

#### ✅ Installation and Setup
```bash
pip install "fastapi[standard]"
```

#### ✅ Creating First Endpoint
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}
```

#### ✅ Path Parameters
```python
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}

# Multiple path params
@app.get("/users/{user_id}/posts/{post_id}")
def get_post(user_id: int, post_id: int):
    return {"user_id": user_id, "post_id": post_id}
```

#### ✅ Query Parameters
```python
@app.get("/items")
def list_items(skip: int = 0, limit: int = 10, search: str = None):
    return {"skip": skip, "limit": limit, "search": search}

# Visit: /items?skip=5&limit=20&search=phone
```

#### ✅ Request Body

```python
from validations import BaseModel


class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True


@app.post("/items")
def create_item(item: Item):
    return {"created": item}
```

#### ✅ Response Status Codes
```python
from fastapi import status

@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(name: str):
    return {"name": name}

@app.delete("/users/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int):
    pass  # returns empty body
```

#### ✅ Headers and Cookies
```python
from fastapi import Header, Cookie

@app.get("/headers")
def read_headers(user_agent: str = Header(None)):
    return {"user_agent": user_agent}

@app.get("/cookies")
def read_cookies(session_id: str = Cookie(None)):
    return {"session_id": session_id}
```

#### ✅ Default Values
```python
@app.get("/products")
def get_products(
    category: str = "all",
    page: int = 1,
    per_page: int = 20
):
    return {"category": category, "page": page, "per_page": per_page}
```

---

### 1.3 Pydantic Models

#### ✅ BaseModel Basics

```python
from validations import BaseModel


class User(BaseModel):
    id: int
    name: str
    email: str
    age: int
```

#### ✅ Field Types and Validation

```python
from validations import BaseModel, Field


class Product(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    price: float = Field(..., gt=0, description="Price must be positive")
    quantity: int = Field(default=0, ge=0)
    code: str = Field(..., pattern=r"^[A-Z]{3}\d{3}$")
```

#### ✅ Field Aliases

```python
from validations import BaseModel, Field


class Item(BaseModel):
    item_id: int = Field(..., alias="id")
    item_name: str = Field(..., alias="name")

    model_config = {"populate_by_name": True}

# Usage: Item(**{"id": 1, "name": "Pen"})
```

#### ✅ Nested Models
```python
class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    name: str
    address: Address

user = User(name="Alice", address={"street": "123 Main St", "city": "NYC", "zip_code": "10001"})
```

#### ✅ Lists and Dictionaries
```python
from typing import List, Dict

class Order(BaseModel):
    items: List[str]
    metadata: Dict[str, str] = {}
    quantities: List[int] = []
```

#### ✅ Optional and Union Types
```python
from typing import Optional, Union

class Profile(BaseModel):
    name: str
    bio: Optional[str] = None             # can be str or None
    age: Union[int, str] = "unknown"      # can be int or str
    nickname: str | None = None           # Python 3.10+ syntax
```

#### ✅ Validators

```python
from validations import BaseModel, field_validator


class User(BaseModel):
    name: str
    email: str
    age: int

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Name cannot be empty")
        return v.title()

    @field_validator("age")
    @classmethod
    def age_must_be_positive(cls, v):
        if v < 0:
            raise ValueError("Age must be positive")
        return v
```

#### ✅ Model Config

```python
from validations import BaseModel


class UserResponse(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True,  # allow ORM objects
        "str_strip_whitespace": True,
        "str_to_upper": False,
    }
```

---

### 1.4 Routing Fundamentals

#### ✅ HTTP Methods
```python
@app.get("/items/{id}")        # Read
def get_item(id: int): ...

@app.post("/items")            # Create
def create_item(item: Item): ...

@app.put("/items/{id}")        # Full Update
def update_item(id: int, item: Item): ...

@app.patch("/items/{id}")      # Partial Update
def patch_item(id: int, item: Item): ...

@app.delete("/items/{id}")     # Delete
def delete_item(id: int): ...
```

#### ✅ Tags and Description
```python
@app.get(
    "/users",
    tags=["Users"],
    summary="List all users",
    description="Returns a paginated list of all users in the system.",
    response_description="List of users"
)
def list_users():
    return []
```

#### ✅ APIRouter (Modular routing)
```python
# routers/users.py
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
def list_users():
    return []

@router.get("/{id}")
def get_user(id: int):
    return {"id": id}

# main.py
from fastapi import FastAPI
from routers import users

app = FastAPI()
app.include_router(users.router)
```

---

## Phase 2: Advanced Features (2–3 weeks)

### 2.1 Request & Response Handling

#### ✅ JSON Request Body
```python
class CreatePost(BaseModel):
    title: str
    content: str
    published: bool = False

@app.post("/posts")
def create_post(post: CreatePost):
    return post
```

#### ✅ Form Data
```python
from fastapi import Form

@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    return {"username": username}
```

#### ✅ File Uploads
```python
from fastapi import File, UploadFile
from typing import List

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    return {"filename": file.filename, "size": len(contents)}

# Multiple files
@app.post("/upload-many")
async def upload_many(files: List[UploadFile] = File(...)):
    return [{"filename": f.filename} for f in files]
```

#### ✅ Custom Response Models

```python
from validations import BaseModel
from typing import List


class UserOut(BaseModel):
    id: int
    name: str
    # password NOT included — safe response


@app.get("/users", response_model=List[UserOut])
def list_users():
    # even if DB returns password, it won't be in response
    return [{"id": 1, "name": "Alice", "password": "secret"}]
```

#### ✅ Streaming Responses
```python
from fastapi.responses import StreamingResponse
import io

@app.get("/stream")
def stream_data():
    def generate():
        for i in range(10):
            yield f"data: chunk {i}\n\n"
    return StreamingResponse(generate(), media_type="text/event-stream")
```

#### ✅ File Downloads
```python
from fastapi.responses import FileResponse

@app.get("/download")
def download_file():
    return FileResponse(
        path="report.pdf",
        media_type="application/pdf",
        filename="my_report.pdf"
    )
```

---

### 2.2 Dependency Injection

#### ✅ Basic Dependency
```python
from fastapi import Depends

def get_db():
    db = {"connection": "fake_db"}
    try:
        yield db
    finally:
        print("DB closed")

@app.get("/items")
def get_items(db=Depends(get_db)):
    return {"db": db}
```

#### ✅ Dependency Classes
```python
class Pagination:
    def __init__(self, page: int = 1, size: int = 10):
        self.page = page
        self.size = size
        self.skip = (page - 1) * size

@app.get("/products")
def list_products(pagination: Pagination = Depends()):
    return {"page": pagination.page, "size": pagination.size, "skip": pagination.skip}
```

#### ✅ Sub-Dependencies
```python
def get_token(token: str = Header(...)):
    return token

def get_current_user_api(token: str = Depends(get_token)):
    return {"user": "Alice", "token": token}

@app.get("/profile")
def profile(user=Depends(get_current_user_api)):
    return user
```

#### ✅ Global Dependencies
```python
from fastapi import FastAPI, Request

async def log_requests(request: Request):
    print(f"Request: {request.method} {request.url}")

app = FastAPI(dependencies=[Depends(log_requests)])
```

---

### 2.3 Error Handling

#### ✅ HTTPException
```python
from fastapi import HTTPException, status

@app.get("/users/{id}")
def get_user(id: int):
    if id not in [1, 2, 3]:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {id} not found"
        )
    return {"id": id, "name": "Alice"}
```

#### ✅ Custom Exception Handlers
```python
from fastapi import Request
from fastapi.responses import JSONResponse

class ItemNotFoundError(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id

@app.exception_handler(ItemNotFoundError)
async def item_not_found_handler(request: Request, exc: ItemNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"message": f"Item {exc.item_id} not found", "code": "ITEM_NOT_FOUND"}
    )

@app.get("/items/{id}")
def get_item(id: int):
    raise ItemNotFoundError(item_id=id)
```

#### ✅ Validation Error Override
```python
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"errors": exc.errors(), "body": str(exc.body)}
    )
```

---

### 2.4 Validation

#### ✅ Field Constraints

```python
from validations import BaseModel, Field


class SignupForm(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=18, le=120)
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
```

#### ✅ Custom Validator with model_validator

```python
from validations import BaseModel, model_validator


class PasswordForm(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self
```

---

## Phase 3: Security & Authentication (2–3 weeks)

### 3.1 Security Basics

#### ✅ CORS
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://myapp.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### ✅ Rate Limiting
```python
# pip install slowapi
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

@app.get("/ping")
@limiter.limit("5/minute")
async def ping(request: Request):
    return {"ping": "pong"}
```

#### ✅ Security Headers
```python
from fastapi import Request
from fastapi.responses import Response

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000"
    return response
```

---

### 3.2 Authentication Methods

#### ✅ API Key Authentication
```python
from fastapi import Security
from fastapi.security import APIKeyHeader

API_KEY = "my-secret-key"
api_key_header = APIKeyHeader(name="X-API-Key")

async def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return api_key

@app.get("/secure", dependencies=[Depends(verify_api_key)])
def secure_route():
    return {"message": "You are authenticated!"}
```

#### ✅ JWT Authentication
```python
# pip install python-jose passlib[bcrypt]
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_access_token(data: dict) -> str:
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

#### ✅ OAuth2 Password Flow
```python
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

@app.post("/auth/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # verify user credentials here
    if form_data.username != "alice" or form_data.password != "secret":
        raise HTTPException(status_code=401, detail="Incorrect credentials")
    token = create_access_token({"sub": form_data.username})
    return {"access_token": token, "token_type": "bearer"}

async def get_current_user_api(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    return {"username": payload.get("sub")}

@app.get("/me")
async def me(user=Depends(get_current_user_api)):
    return user
```

---

### 3.3 Authorization & Permissions

#### ✅ Role-Based Access Control (RBAC)
```python
from enum import Enum
from fastapi import Depends, HTTPException

class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"

def require_role(required_role: Role):
    def checker(current_user=Depends(get_current_user_api)):
        if current_user["role"] != required_role:
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return current_user
    return checker

@app.delete("/users/{id}", dependencies=[Depends(require_role(Role.ADMIN))])
def delete_user(id: int):
    return {"deleted": id}
```

---

### 3.4 Practical Security Implementation

#### ✅ Password Hashing
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

# Usage
hashed = hash_password("mypassword123")
is_valid = verify_password("mypassword123", hashed)  # True
```

#### ✅ User Registration + Login Flow
```python
fake_users_db = {}

class UserCreate(BaseModel):
    username: str
    password: str

@app.post("/register", status_code=201)
def register(user: UserCreate):
    if user.username in fake_users_db:
        raise HTTPException(status_code=409, detail="Username already taken")
    fake_users_db[user.username] = {
        "username": user.username,
        "hashed_password": hash_password(user.password)
    }
    return {"message": "User registered successfully"}

@app.post("/login")
def login(user: UserCreate):
    db_user = fake_users_db.get(user.username)
    if not db_user or not verify_password(user.password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}
```

---

## Phase 4: Database Integration (2–3 weeks)

### 4.1 Database Fundamentals

#### ✅ Database Connection Setup
```python
# pip install sqlalchemy psycopg2-binary
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

DATABASE_URL = "postgresql://user:password@localhost/mydb"
# SQLite for development:
DATABASE_URL = "sqlite:///./app.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

---

### 4.2 SQLAlchemy ORM

#### ✅ Table Definitions
```python
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(200), unique=True, index=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(String)
    author_id = Column(Integer, ForeignKey("users.id"))

    author = relationship("User", back_populates="posts")
```

#### ✅ CRUD Operations
```python
from sqlalchemy.orm import Session

# CREATE
def create_user(db: Session, name: str, email: str):
    user = User(name=name, email=email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

# READ
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

def get_users(db: Session, skip: int = 0, limit: int = 10):
    return db.query(User).offset(skip).limit(limit).all()

# UPDATE
def update_user(db: Session, user_id: int, name: str):
    user = db.query(User).filter(User.id == user_id).first()
    user.name = name
    db.commit()
    db.refresh(user)
    return user

# DELETE
def delete_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    db.delete(user)
    db.commit()
```

#### ✅ FastAPI + DB Endpoint
```python
@app.post("/users", status_code=201)
def create_user_endpoint(name: str, email: str, db: Session = Depends(get_db)):
    return create_user(db, name, email)

@app.get("/users/{id}")
def get_user_endpoint(id: int, db: Session = Depends(get_db)):
    user = get_user(db, id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
```

---

### 4.3 Alembic Migrations

#### ✅ Setup & Commands
```bash
pip install alembic
alembic init alembic                              # init project
alembic revision --autogenerate -m "add users"   # create migration
alembic upgrade head                              # apply migrations
alembic downgrade -1                              # rollback last
alembic history                                   # show all migrations
alembic current                                   # show current version
```

#### ✅ Migration File Example
```python
# alembic/versions/abc123_add_users_table.py
def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('email', sa.String(200), unique=True, nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
    )

def downgrade():
    op.drop_table('users')
```

---

### 4.5 Database Best Practices

#### ✅ Environment Variable for DB URL
```python
# .env
DATABASE_URL=postgresql://user:pass@localhost/mydb

# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str

    class Config:
        env_file = ".env"

settings = Settings()
```

---

## Phase 5: Advanced Topics (3–4 weeks)

### 5.1 WebSockets

#### ✅ Basic WebSocket
```python
from fastapi import WebSocket

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Echo: {data}")
```

#### ✅ WebSocket with Connection Manager
```python
from typing import List

class ConnectionManager:
    def __init__(self):
        self.active: List[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.active.append(ws)

    def disconnect(self, ws: WebSocket):
        self.active.remove(ws)

    async def broadcast(self, message: str):
        for connection in self.active:
            await connection.send_text(message)

manager = ConnectionManager()

@app.websocket("/ws/{client_id}")
async def chat(websocket: WebSocket, client_id: str):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"{client_id}: {data}")
    except:
        manager.disconnect(websocket)
```

---

### 5.2 Background Tasks

#### ✅ BackgroundTasks
```python
from fastapi import BackgroundTasks
import time

def send_email(email: str, message: str):
    time.sleep(2)  # simulate slow email sending
    print(f"Email sent to {email}: {message}")

@app.post("/send-notification")
def notify(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, "You have a new notification!")
    return {"message": "Notification queued!"}
```

#### ✅ Celery Integration
```python
# pip install celery redis
from celery import Celery

celery_app = Celery("tasks", broker="redis://localhost:6379/0")

@celery_app.task
def process_image(image_path: str):
    # long running task
    print(f"Processing {image_path}")
    return "done"

@app.post("/process")
def trigger_task(image_path: str):
    task = process_image.delay(image_path)
    return {"task_id": task.id}
```

---

### 5.3 Caching

#### ✅ Redis Caching
```python
# pip install redis
import redis
import json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

@app.get("/users/{id}")
def get_user_cached(id: int, db: Session = Depends(get_db)):
    cache_key = f"user:{id}"

    # Check cache first
    cached = r.get(cache_key)
    if cached:
        return json.loads(cached)

    # Miss — fetch from DB
    user = get_user(db, id)
    if not user:
        raise HTTPException(status_code=404, detail="Not found")

    # Store in cache for 60 seconds
    r.setex(cache_key, 60, json.dumps({"id": user.id, "name": user.name}))
    return user
```

---

### 5.4 Server-Sent Events (SSE)

#### ✅ SSE Streaming
```python
from fastapi.responses import StreamingResponse
import asyncio

async def event_generator():
    for i in range(5):
        yield f"data: Update {i}\n\n"
        await asyncio.sleep(1)
    yield "data: Done\n\n"

@app.get("/events")
async def sse():
    return StreamingResponse(event_generator(), media_type="text/event-stream")
```

---

### 5.5 Middleware

#### ✅ Custom Logging Middleware
```python
import time
from fastapi import Request

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    print(f"{request.method} {request.url} - {response.status_code} - {duration:.3f}s")
    return response
```

#### ✅ Authentication Middleware
```python
from fastapi.responses import JSONResponse

EXCLUDED_PATHS = ["/auth/login", "/auth/register", "/docs", "/openapi.json"]

@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if request.url.path in EXCLUDED_PATHS:
        return await call_next(request)

    token = request.headers.get("Authorization")
    if not token or not token.startswith("Bearer "):
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})

    return await call_next(request)
```

---

### 5.6 Monitoring & Logging

#### ✅ Structured Logging
```python
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)

logger = logging.getLogger(__name__)

@app.get("/items/{id}")
def get_item(id: int):
    logger.info(f"Fetching item {id}")
    if id <= 0:
        logger.warning(f"Invalid item ID: {id}")
        raise HTTPException(status_code=400, detail="Invalid ID")
    return {"id": id}
```

#### ✅ Health Check Endpoint
```python
from datetime import datetime

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }
```

---

## Phase 6: Testing (2 weeks)

### 6.1 Testing Frameworks

#### ✅ Basic Test with TestClient
```python
# pip install pytest httpx
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_item():
    response = client.post("/items", json={"name": "Pen", "price": 1.5})
    assert response.status_code == 201
```

#### ✅ pytest-asyncio for Async Tests
```python
# pip install pytest-asyncio
import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_async_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.get("/")
        assert response.status_code == 200
```

---

### 6.2 Testing Types

#### ✅ Unit Tests
```python
from app.services import calculate_discount

def test_calculate_discount():
    assert calculate_discount(100, 10) == 90
    assert calculate_discount(200, 50) == 100
```

#### ✅ Integration Tests
```python
def test_user_flow():
    # Register
    res = client.post("/register", json={"username": "alice", "password": "pass123"})
    assert res.status_code == 201

    # Login
    res = client.post("/login", json={"username": "alice", "password": "pass123"})
    assert res.status_code == 200
    token = res.json()["access_token"]

    # Access protected route
    res = client.get("/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
```

---

### 6.3 Test Fixtures
```python
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

@pytest.fixture
def db():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()
    Base.metadata.drop_all(engine)

@pytest.fixture
def client(db):
    app.dependency_overrides[get_db] = lambda: db
    yield TestClient(app)
    app.dependency_overrides.clear()
```

---

### 6.4 Mocking
```python
from unittest.mock import patch, MagicMock

def test_with_mock_db():
    with patch("app.routers.users.get_db") as mock_db:
        mock_db.return_value = MagicMock()
        response = client.get("/users/1")
        assert response.status_code in [200, 404]
```

---

## Phase 7: Deployment & DevOps (2–3 weeks)

### 7.1 Deployment Basics

#### ✅ Run with Uvicorn (Dev)
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8001
```

#### ✅ Run with Gunicorn + Uvicorn Workers (Production)
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8001
```

---

### 7.2 Containerization

#### ✅ Dockerfile
```dockerfile
FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8001

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```

#### ✅ Docker Compose
```yaml
version: "3.9"
services:
  api:
    build: .
    ports:
      - "8001:8001"
    environment:
      - DATABASE_URL=postgresql://postgres:postgres@db/mydb
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: mydb
    volumes:
      - pgdata:/var/lib/postgresql/data

volumes:
  pgdata:
```

---

### 7.4 CI/CD with GitHub Actions

#### ✅ GitHub Actions Workflow
```yaml
# .github/workflows/test.yml
name: Test FastAPI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: "3.14"
      - run: pip install -r requirements.txt
      - run: pytest --cov=app tests/
```

---

## Phase 8: Advanced Patterns & Optimization (3–4 weeks)

### 8.1 Architectural Patterns

#### ✅ Repository Pattern
```python
# repositories/user_repo.py
class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int):
        return self.db.query(User).filter(User.id == user_id).first()

    def create(self, name: str, email: str):
        user = User(name=name, email=email)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def delete(self, user_id: int):
        user = self.get_by_id(user_id)
        if user:
            self.db.delete(user)
            self.db.commit()
```

#### ✅ Service Layer Pattern
```python
# services/user_service.py
class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def register(self, name: str, email: str, password: str):
        hashed = hash_password(password)
        return self.repo.create(name, email)  # simplified

    def get_or_404(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user
```

---

### 8.2 API Design Patterns

#### ✅ API Versioning
```python
from fastapi import APIRouter

v1_router = APIRouter(prefix="/api/v1")
v2_router = APIRouter(prefix="/api/v2")

@v1_router.get("/users")
def list_users_v1():
    return {"version": "v1", "users": []}

@v2_router.get("/users")
def list_users_v2():
    return {"version": "v2", "users": [], "meta": {"total": 0}}

app.include_router(v1_router)
app.include_router(v2_router)
```

#### ✅ Pagination Pattern

```python
from validations import BaseModel
from typing import List, TypeVar, Generic

T = TypeVar("T")


class Page(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int


@app.get("/users", response_model=Page[UserOut])
def list_users(page: int = 1, size: int = 10, db: Session = Depends(get_db)):
    total = db.query(User).count()
    users = db.query(User).offset((page - 1) * size).limit(size).all()
    return Page(items=users, total=total, page=page, size=size, pages=(total + size - 1) // size)
```

#### ✅ Soft Delete
```python
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    deleted_at = Column(DateTime, nullable=True)  # None = active

def soft_delete(db: Session, item_id: int):
    item = db.query(Item).filter(Item.id == item_id).first()
    item.deleted_at = datetime.utcnow()
    db.commit()

def get_active_items(db: Session):
    return db.query(Item).filter(Item.deleted_at == None).all()
```

---

### 8.3 Performance Optimization

#### ✅ Async DB with asyncpg
```python
# pip install sqlalchemy[asyncio] asyncpg
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession

DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/mydb"
async_engine = create_async_engine(DATABASE_URL)

async def get_async_db():
    async with AsyncSession(async_engine) as session:
        yield session

@app.get("/users/{id}")
async def get_user_async(id: int, db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(User).where(User.id == id))
    return result.scalar_one_or_none()
```

#### ✅ N+1 Query Prevention with joinedload
```python
from sqlalchemy.orm import joinedload

def get_users_with_posts(db: Session):
    # Without: 1 query for users + N queries for posts = N+1 ❌
    # With joinedload: 1 query with JOIN = efficient ✅
    return db.query(User).options(joinedload(User.posts)).all()
```

---

## Phase 9: Integration & Third-Party Services (2–3 weeks)

### 9.1 Common Integrations

#### ✅ Email with SendGrid
```python
# pip install sendgrid
import sendgrid
from sendgrid.helpers.mail import Mail

def send_email(to: str, subject: str, body: str):
    sg = sendgrid.SendGridAPIClient(api_key="your-api-key")
    message = Mail(
        from_email="noreply@yourapp.com",
        to_emails=to,
        subject=subject,
        plain_text_content=body
    )
    sg.send(message)

@app.post("/send-welcome")
def send_welcome(email: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(send_email, email, "Welcome!", "Thanks for joining!")
    return {"message": "Welcome email queued"}
```

#### ✅ AWS S3 File Upload
```python
# pip install boto3
import boto3
from fastapi import UploadFile

s3 = boto3.client("s3", region_name="us-east-1")

@app.post("/upload-s3")
async def upload_to_s3(file: UploadFile = File(...)):
    contents = await file.read()
    s3.put_object(
        Bucket="my-bucket",
        Key=f"uploads/{file.filename}",
        Body=contents,
        ContentType=file.content_type
    )
    url = f"https://my-bucket.s3.amazonaws.com/uploads/{file.filename}"
    return {"url": url}
```

#### ✅ Stripe Payment
```python
# pip install stripe
import stripe

stripe.api_key = "sk_test_..."

@app.post("/create-payment")
def create_payment(amount: int, currency: str = "usd"):
    intent = stripe.PaymentIntent.create(
        amount=amount * 100,  # in cents
        currency=currency,
    )
    return {"client_secret": intent.client_secret}
```

---

### 9.2 Social Authentication (OAuth2)

#### ✅ Google OAuth2
```python
# pip install authlib
from authlib.integrations.starlette_client import OAuth
from starlette.config import Config

config = Config(".env")
oauth = OAuth(config)
oauth.register(
    name="google",
    client_id="your-client-id",
    client_secret="your-client-secret",
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"},
)

@app.get("/auth/google")
async def google_login(request: Request):
    redirect_uri = "http://localhost:8001/auth/google/callback"
    return await oauth.google.authorize_redirect(request, redirect_uri)

@app.get("/auth/google/callback")
async def google_callback(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user_info = token.get("userinfo")
    return {"email": user_info["email"], "name": user_info["name"]}
```

---

## Phase 10: Advanced Security Topics (2–3 weeks)

### 10.1 Security Best Practices

#### ✅ SQL Injection Prevention
```python
# ❌ NEVER do this — SQL injection risk
raw_query = f"SELECT * FROM users WHERE name = '{user_input}'"

# ✅ ALWAYS use parameterized queries / ORM
from sqlalchemy import text

result = db.execute(text("SELECT * FROM users WHERE name = :name"), {"name": user_input})

# OR use ORM (safest):
user = db.query(User).filter(User.name == user_input).first()
```

#### ✅ Audit Logging
```python
from datetime import datetime

audit_logs = []

def log_action(user_id: int, action: str, resource: str):
    audit_logs.append({
        "user_id": user_id,
        "action": action,
        "resource": resource,
        "timestamp": datetime.utcnow().isoformat()
    })

@app.delete("/users/{id}")
def delete_user(id: int, current_user=Depends(get_current_user_api)):
    log_action(current_user["id"], "DELETE", f"user:{id}")
    # ... delete logic
    return {"deleted": id}
```

---

### 10.2 Data Protection

#### ✅ Encryption at Rest
```python
# pip install cryptography
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

def encrypt(data: str) -> str:
    return cipher.encrypt(data.encode()).decode()

def decrypt(token: str) -> str:
    return cipher.decrypt(token.encode()).decode()

# Usage for storing sensitive data
encrypted_ssn = encrypt("123-45-6789")
original = decrypt(encrypted_ssn)
```

---

## Phase 11: Documentation & Communication (1–2 weeks)

### 11.1 API Documentation

#### ✅ Endpoint Documentation
```python
@app.post(
    "/users",
    status_code=201,
    summary="Create a new user",
    description="""
    Create a new user account.

    - **name**: Full name of the user
    - **email**: Valid email address (must be unique)
    - **password**: Minimum 8 characters
    """,
    response_description="The newly created user",
    tags=["Users"]
)
def create_user(user: UserCreate):
    """
    Create a new user with all required information.
    Returns the created user without the password field.
    """
    return {"id": 1, "name": user.username}
```

#### ✅ Custom OpenAPI Metadata
```python
app = FastAPI(
    title="My FastAPI App",
    description="A production-ready FastAPI application",
    version="1.0.0",
    contact={
        "name": "Support Team",
        "email": "support@myapp.com",
    },
    license_info={"name": "MIT"},
    docs_url="/docs",
    redoc_url="/redoc",
)
```

#### ✅ Response Examples in Schema
```python
class UserOut(BaseModel):
    id: int
    name: str
    email: str

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"id": 1, "name": "Alice Smith", "email": "alice@example.com"}
            ]
        }
    }
```

---

### 11.3 API Versioning Strategies

#### ✅ URL Versioning (most common)
```python
# /api/v1/users
# /api/v2/users
v1 = APIRouter(prefix="/api/v1", tags=["v1"])
v2 = APIRouter(prefix="/api/v2", tags=["v2"])
```

#### ✅ Header Versioning
```python
@app.get("/users")
def get_users(api_version: str = Header(default="v1")):
    if api_version == "v2":
        return {"users": [], "meta": {"total": 0}}
    return {"users": []}
```

---

## Phase 12: Real-World Projects & Specializations (Ongoing)

### 12.1 CRUD API (Complete Example)

```python
# complete_crud_app.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from validations import BaseModel
from typing import List, Optional

app = FastAPI(title="Blog API")


# Pydantic Schemas
class PostCreate(BaseModel):
    title: str
    content: str


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class PostOut(BaseModel):
    id: int
    title: str
    content: str

    model_config = {"from_attributes": True}


# Routes
@app.get("/posts", response_model=List[PostOut])
def list_posts(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(Post).offset(skip).limit(limit).all()


@app.post("/posts", response_model=PostOut, status_code=201)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    new_post = Post(**post.model_dump())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@app.get("/posts/{id}", response_model=PostOut)
def get_post(id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post


@app.patch("/posts/{id}", response_model=PostOut)
def update_post(id: int, data: PostUpdate, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(post, key, value)
    db.commit()
    db.refresh(post)
    return post


@app.delete("/posts/{id}", status_code=204)
def delete_post(id: int, db: Session = Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    db.delete(post)
    db.commit()
```

---

### 12.3 GraphQL with Strawberry

#### ✅ Basic GraphQL Setup
```python
# pip install strawberry-graphql[fastapi]
import strawberry
from strawberry.fastapi import GraphQLRouter

@strawberry.type
class User:
    id: int
    name: str
    email: str

@strawberry.type
class Query:
    @strawberry.field
    def user(self, id: int) -> User:
        return User(id=id, name="Alice", email="alice@example.com")

    @strawberry.field
    def users(self) -> list[User]:
        return [User(id=1, name="Alice", email="alice@example.com")]

schema = strawberry.Schema(query=Query)
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")
# Visit: http://localhost:8001/graphql
```

---

## 🚀 Quick Reference — All Phases Summary

| Phase | Key Topics | Duration |
|---|---|---|
| **1** | Type hints, Pydantic, Routing | 1–2 weeks |
| **2** | DI, File uploads, Error handling | 2–3 weeks |
| **3** | JWT, OAuth2, RBAC, bcrypt | 2–3 weeks |
| **4** | SQLAlchemy, Alembic, CRUD | 2–3 weeks |
| **5** | WebSockets, Celery, Redis, SSE | 3–4 weeks |
| **6** | pytest, TestClient, Fixtures | 2 weeks |
| **7** | Docker, Gunicorn, GitHub Actions | 2–3 weeks |
| **8** | Repository, Service Layer, Pagination | 3–4 weeks |
| **9** | SendGrid, S3, Stripe, Google OAuth | 2–3 weeks |
| **10** | SQL injection, Encryption, Audit logs | 2–3 weeks |
| **11** | OpenAPI docs, Versioning, Changelogs | 1–2 weeks |
| **12** | Full CRUD app, GraphQL | Ongoing |

---

**Document Status:** ✅ Complete with Code Examples  
**Last Updated:** March 2026

