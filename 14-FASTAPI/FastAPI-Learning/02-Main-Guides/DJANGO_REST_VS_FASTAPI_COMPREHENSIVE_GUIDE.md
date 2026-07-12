# Comprehensive Comparison: Django REST Framework vs FastAPI

**Last Updated:** March 2026

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Quick Comparison Table](#quick-comparison-table)
3. [Detailed Architecture Comparison](#detailed-architecture-comparison)
4. [🔄 DRF Concept → FastAPI Equivalent (Mapping Table)](#-drf-concept--fastapi-equivalent-mapping-table) 🗺️ **ROSETTA STONE — Every DRF concept mapped to FastAPI**
   - 📦 Serialization & Validation (26 mappings)
   - 🌐 Views & Routing (26 mappings)
   - 🔒 Authentication & Permissions (17 mappings)
   - 🗄️ Database & ORM (16 mappings)
   - ⚡ Request Handling (10 mappings)
   - 📤 Response Handling (13 mappings)
   - 🛠️ Middleware, Settings & Config (15 mappings)
   - 🧪 Testing (7 mappings)
   - 🔄 Advanced Features (35 mappings)
5. [Django REST Framework Overview](#django-rest-framework-overview)
6. [FastAPI Newcomer Essentials](#fastapi-newcomer-essentials) ⭐ **START HERE — Install, Run, Build**
   - 🚀 Getting Started: Installation & First Project
   - ⚡ Async/Await Explained (CRITICAL — read before anything else)
   - 📁 Project Structure and APIRouter
   - ❗ HTTPException and Custom Error Handling
   - 🔧 Middleware in FastAPI
   - ⚙️ Environment Variables and Settings (Pydantic BaseSettings)
   - 🔷 Optional, Union, and Advanced Pydantic Types
   - 📨 Request Headers and Form Data
   - 🔄 Lifespan Events (Startup / Shutdown)
   - 🧪 Testing in FastAPI
   - 🗃️ Database with SQLAlchemy (Step by Step)
   - 📋 Complete Working app.py Example
7. [FastAPI Overview — Deep Dive](#fastapi-overview) 📖 Read after getting the app running
   - Core Component 1: Pydantic Models (1.1 – 1.5)
   - Core Component 2: Path Operations / Routes (2.1 – 2.5)
   - Core Component 3: Dependency Injection (3.1 – 3.4)
   - Core Component 4: Security & Authentication (4.1 – 4.4)
   - Core Component 5: Built-in Features (5.1 – 5.8)
8. [Side-by-Side Feature Comparison](#side-by-side-feature-comparison)
9. [Complete FastAPI Learning Path](#complete-fastapi-learning-path) — 12 Phases
10. [🎯 FastAPI Interview & Job Readiness Guide](#-fastapi-interview--job-readiness-guide) 🔥 **READ BEFORE ANY INTERVIEW**
   - 1. Alembic Migrations (schema changes in production)
   - 2. OAuth2PasswordBearer (standard FastAPI auth)
   - 3. RBAC — Role-Based Access Control
   - 4. Rate Limiting with SlowAPI
   - 5. API Versioning
   - 6. Repository + Service Layer Pattern
   - 7. Access Token + Refresh Token Flow
   - 8. Pagination (Offset + Cursor)
   - 9. Health Check Endpoint
   - 10. Async SQLAlchemy
   - 11. httpx — Calling External APIs
   - 12. Redis Caching
   - 13. Pydantic v2 Key Changes
   - 14. Dockerizing a FastAPI App
   - ✅ Job Readiness Checklist
11. [Code Examples Comparison](#code-examples-comparison)
12. [When to Use Which](#when-to-use-which)
13. [Migration Guide](#migration-guide)
14. [Performance Benchmarks](#performance-benchmarks)
15. [Ecosystem and Community](#ecosystem-and-community)

> 💡 **Recommended Reading Order for a FastAPI Newcomer:**
> Section 4 (Mapping Table) → Section 6 (Install & Run) → Section 7 (Deep Theory) → Section 8 (Compare with Django) → Section 9 (Learning Path) → Section 10 (Job Readiness)

---

## Executive Summary

| Aspect | Django REST Framework | FastAPI |
|--------|----------------------|---------|
| **Framework Type** | Traditional web framework with REST API addon | Modern async-first API framework |
| **Python Version** | Python 3.6+ | Python 3.6+ |
| **Speed** | Moderate (WSGI-based) | Very Fast (ASGI-based, async) |
| **Learning Curve** | Moderate to Steep | Gentle to Moderate |
| **Maturity** | Highly Mature (10+ years) | Newer but Stable (3+ years) |
| **Job Market** | Abundant | Growing Rapidly |
| **Best For** | Large applications, monoliths, traditional web apps | Microservices, APIs, real-time applications |
| **Built-in Features** | ORM, Admin panel, Auth, Migrations | Minimal (more flexible) |
| **Performance** | Good | Excellent |
| **Data Validation** | Django ORM + Serializers | Pydantic models |
| **Type Hints** | Optional | Required/Strong |
| **Async Support** | Limited (recent versions) | Native & First-class |

---

## Quick Comparison Table

### Core Features Comparison

| Feature | Django REST | FastAPI | Winner |
|---------|------------|---------|--------|
| **API Development Speed** | Moderate | Very Fast | FastAPI |
| **Type Safety** | Optional | Enforced | FastAPI |
| **Automatic API Docs** | Manual (with DRF) | Built-in (Swagger/ReDoc) | FastAPI |
| **Async/Await** | Recent additions | Native | FastAPI |
| **Validation** | Serializers | Pydantic | Tie |
| **Authentication** | Multiple options | Manual/3rd party | DRF |
| **Database ORM** | Django ORM (included) | SQLAlchemy/Tortoise | DRF |
| **Permission System** | Comprehensive | Depends | DRF |
| **Admin Panel** | Built-in | None | DRF |
| **Learning Resources** | Extensive | Growing | DRF |
| **Community Size** | Large, Mature | Growing Rapidly | DRF |
| **Testing Support** | Excellent | Excellent | Tie |
| **Middleware Support** | Extensive | ASGI Middleware | Tie |
| **Deployment Options** | Gunicorn, uWSGI, etc. | Uvicorn, Daphne, Hypercorn | Tie |
| **WebSocket Support** | Limited | Native | FastAPI |
| **GraphQL Support** | Available (3rd party) | Available (3rd party) | Tie |
| **Rate Limiting** | 3rd party | 3rd party | Tie |
| **CORS Support** | Built-in | Built-in | Tie |
| **File Upload** | Built-in | Built-in | Tie |

---

## Detailed Architecture Comparison

### Django REST Framework Architecture

```
Django Application
├── URLs/Routing
├── Views (Function-based or Class-based)
├── Serializers (Validation & Transformation)
├── Permissions & Authentication
├── Middleware
├── Models (ORM)
├── Migrations
├── Admin Panel
└── Static/Media Files
```

**Request Flow:**
1. HTTP Request → URL Router
2. URL Router → View/ViewSet
3. View → Authentication & Permission Check
4. View → Serializer (Validation)
5. View → Database (Models)
6. View → Serializer (Response)
7. HTTP Response

**Server:** WSGI (Gunicorn, uWSGI)

### FastAPI Architecture

```
FastAPI Application
├── Main App Instance
├── Routes/Endpoints (Path Operations)
├── Request/Response Models (Pydantic)
├── Dependency Injection System
├── Middleware
├── Background Tasks
├── WebSocket Support
└── Async Task Queues (Optional)
```

**Request Flow:**
1. HTTP Request → Route Handler
2. Route Handler → Request Validation (Pydantic)
3. Dependency Resolution (DI)
4. Business Logic Execution
5. Response Model Serialization
6. HTTP Response

**Server:** ASGI (Uvicorn, Hypercorn, Daphne)

---

## 🔄 DRF Concept → FastAPI Equivalent (Mapping Table)

> Use this table as your **Rosetta Stone** when migrating from DRF to FastAPI.
> Every major DRF concept has a FastAPI counterpart listed here.

### 📦 Serialization & Validation

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Serialization** (output) | `serializers.Serializer` / `ModelSerializer` | **Pydantic Response Model** | `class ItemOut(BaseModel)` + `response_model=ItemOut` | DRF serializes ORM → JSON; FastAPI uses Pydantic to shape the response |
| **Deserialization** (input) | `serializer.is_valid()` + `serializer.validated_data` | **Pydantic Request Model** | `class ItemIn(BaseModel)` as a function parameter | FastAPI auto-validates and rejects with 422 on bad input |
| **ModelSerializer** | `class BookSerializer(ModelSerializer): class Meta: model = Book` | **SQLAlchemy schema + Pydantic** | `class BookCreate(BaseModel)` + SQLAlchemy model separately | No direct equivalent; schema and ORM model are kept separate |
| **Nested Serializers** | `AuthorSerializer` inside `BookSerializer` | **Nested Pydantic Models** | `class Book(BaseModel): author: Author` | Pydantic nesting is cleaner and type-safe |
| **Field-level validation** | `def validate_title(self, value)` | **Pydantic `@field_validator`** | `@field_validator('title') def check_title(cls, v)` | Pydantic v2 uses `@field_validator`; v1 uses `@validator` |
| **Object-level validation** | `def validate(self, data)` | **Pydantic `@model_validator`** | `@model_validator(mode='after') def check_model(self)` | Cross-field validation |
| **`read_only` / `write_only` fields** | `read_only=True` / `write_only=True` on fields | **Separate In/Out schemas** | `class UserCreate(BaseModel)` vs `class UserOut(BaseModel)` | FastAPI best practice: one schema for input, one for output |
| **`SerializerMethodField`** | `field = SerializerMethodField()` + `def get_field(self, obj)` | **Pydantic `@computed_field`** | `@computed_field @property def full_name(self) -> str` | Or use `@property` with `model_config` |
| **`to_representation()`** | `def to_representation(self, instance)` | **Custom `model_validator` or `__init__`** | Override `model_post_init` or use `@model_validator` | |
| **Serializer `context`** | `serializer = BookSerializer(context={'request': request})` | **FastAPI `Depends` / `Request`** | `async def endpoint(request: Request, db: Session = Depends(get_db))` | Pass extra data via Dependency Injection |
| **`many=True` (list output)** | `BookSerializer(queryset, many=True)` | **`List[BookOut]` response model** | `response_model=List[BookOut]` | FastAPI handles list serialization automatically |
| **Optional / nullable field** | `title = serializers.CharField(required=False, allow_null=True)` | **`Optional[T] = None`** | `title: Optional[str] = None` | Pydantic `Optional` is the DRF `required=False` equivalent |
| **`EmailField`** | `email = serializers.EmailField()` | **`EmailStr`** | `from pydantic import EmailStr; email: EmailStr` | Auto-validates email format |
| **`URLField`** | `website = serializers.URLField()` | **`HttpUrl`** | `from pydantic import HttpUrl; website: HttpUrl` | Auto-validates URL format |
| **Field constraints** | `title = CharField(min_length=3, max_length=100)` | **Pydantic `Field()`** | `title: str = Field(..., min_length=3, max_length=100)` | `gt`, `ge`, `lt`, `le` for numbers; `min_length`, `max_length` for strings |
| **`allow_blank=True`** | `CharField(allow_blank=True)` | **`str = ""`** | `title: str = ""` or `title: Optional[str] = None` | Use `""` default or `Optional[str]` |
| **`source=` on field** | `author_name = CharField(source='author.name')` | **`@computed_field`** | `@computed_field @property def author_name(self) -> str: return self.author.name` | Pydantic computes from nested object |
| **`.dict()` / `.json()`** *(Pydantic v1)* | N/A — DRF uses `.data` | **`.dict()` → `.model_dump()`** *(Pydantic v2)* | `user.model_dump()` / `user.model_dump_json()` | v1: `.dict()` / `.json()`; v2: `.model_dump()` / `.model_dump_json()` |
| **`orm_mode = True`** *(Pydantic v1)* | `ModelSerializer` auto-reads ORM | **`from_attributes = True`** *(Pydantic v2)* | `model_config = {"from_attributes": True}` | Allows reading SQLAlchemy ORM objects into Pydantic models |
| **`@validator`** *(Pydantic v1)* | `def validate_field(self, value)` | **`@field_validator`** *(Pydantic v2)* | `@field_validator('name') @classmethod def check(cls, v)` | v1: `@validator`; v2: `@field_validator` (classmethod required) |
| **`@root_validator`** *(Pydantic v1)* | `def validate(self, data)` | **`@model_validator`** *(Pydantic v2)* | `@model_validator(mode='after') def check(self)` | Cross-field validation |
| **`.copy()`** *(Pydantic v1)* | N/A | **`.model_copy()`** *(Pydantic v2)* | `user.model_copy(update={"name": "New"})` | v1: `.copy()`; v2: `.model_copy()` |
| **`schema_extra`** *(Pydantic v1)* | `class Config: schema_extra = {...}` | **`json_schema_extra`** *(Pydantic v2)* | `model_config = ConfigDict(json_schema_extra={"example": {...}})` | API docs examples |
| **`@computed_field` (new in v2)** | `SerializerMethodField` | **`@computed_field`** | `@computed_field @property def full_name(self) -> str: return ...` | Replaces `SerializerMethodField` cleanly |

---

### 🌐 Views & Routing

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Function-Based View** | `@api_view(['GET', 'POST'])` | **Path Operation Function** | `@app.get('/items')` / `@router.post('/items')` | FastAPI decorators ARE the view definition |
| **Class-Based View** | `class BookView(APIView)` | **No direct CBV** | Use plain functions + `APIRouter` | FastAPI is function-first; no class-based views |
| **ViewSet** | `class BookViewSet(ModelViewSet)` | **APIRouter with CRUD functions** | `router = APIRouter()` + individual `@router.get/post/put/delete` | FastAPI separates each operation explicitly |
| **`list()` action** | `def list(self, request)` | **`GET /items/`** | `@router.get('/', response_model=List[ItemOut])` | |
| **`retrieve()` action** | `def retrieve(self, request, pk)` | **`GET /items/{id}`** | `@router.get('/{item_id}', response_model=ItemOut)` | |
| **`create()` action** | `def create(self, request)` | **`POST /items/`** | `@router.post('/', response_model=ItemOut, status_code=201)` | |
| **`update()` action** | `def update(self, request, pk)` | **`PUT /items/{id}`** | `@router.put('/{item_id}', response_model=ItemOut)` | |
| **`partial_update()` action** | `def partial_update(self, request, pk)` | **`PATCH /items/{id}`** | `@router.patch('/{item_id}', response_model=ItemOut)` | Use `Optional` fields in Pydantic model |
| **`destroy()` action** | `def destroy(self, request, pk)` | **`DELETE /items/{id}`** | `@router.delete('/{item_id}', status_code=204)` | |
| **`@action` decorator** | `@action(detail=True, methods=['post'])` | **New route function** | `@router.post('/{item_id}/publish')` | Just add a new path operation |
| **Router (`DefaultRouter`)** | `router.register('books', BookViewSet)` | **`APIRouter` + `include_router`** | `app.include_router(router, prefix='/books')` | FastAPI router is more explicit |
| **`urlpatterns`** | `path('books/', include(router.urls))` | **`app.include_router(router)`** | `app.include_router(book_router, prefix='/api/v1')` | Cleaner prefix handling |
| **`reverse()` / URL names** | `reverse('book-list')` | **No built-in URL naming** | Hardcode paths or use `request.url_for('route_name')` | |
| **`ListAPIView`** | `class BookList(generics.ListAPIView)` | **`GET /books/`** | `@router.get('/', response_model=List[BookOut])` | Generic list view |
| **`CreateAPIView`** | `class BookCreate(generics.CreateAPIView)` | **`POST /books/`** | `@router.post('/', response_model=BookOut, status_code=201)` | Generic create view |
| **`RetrieveAPIView`** | `class BookDetail(generics.RetrieveAPIView)` | **`GET /books/{id}`** | `@router.get('/{book_id}', response_model=BookOut)` | Generic retrieve view |
| **`UpdateAPIView`** | `class BookUpdate(generics.UpdateAPIView)` | **`PUT /books/{id}`** | `@router.put('/{book_id}', response_model=BookOut)` | Generic update view |
| **`DestroyAPIView`** | `class BookDelete(generics.DestroyAPIView)` | **`DELETE /books/{id}`** | `@router.delete('/{book_id}', status_code=204)` | Generic delete view |
| **`ListCreateAPIView`** | `class BookListCreate(generics.ListCreateAPIView)` | **Two separate route functions** | `@router.get('/')` + `@router.post('/')` | FastAPI splits list & create explicitly |
| **`RetrieveUpdateDestroyAPIView`** | `class BookRUD(generics.RetrieveUpdateDestroyAPIView)` | **Three separate route functions** | `@router.get('/{id}')` + `@router.put()` + `@router.delete()` | No combined generic; explicit is better |
| **`perform_create()`** | `def perform_create(self, serializer): serializer.save(owner=self.request.user)` | **Custom logic before `db.add()`** | `new_book = Book(**data.model_dump(), owner_id=current_user.id)` | Inject extra data when saving |
| **`perform_update()`** | `def perform_update(self, serializer): serializer.save()` | **Custom logic before `db.commit()`** | Update fields, set `updated_at`, call service | |
| **`perform_destroy()`** | `def perform_destroy(self, instance): instance.delete()` | **Custom logic before `db.delete()`** | `db.delete(obj); db.commit()` or soft-delete | |
| **`get_queryset()`** | `def get_queryset(self): return Book.objects.filter(owner=self.request.user)` | **Custom DB query in function** | `db.query(Book).filter(Book.owner_id == current_user.id).all()` | Filter queryset per-user |
| **`get_serializer_class()`** | `def get_serializer_class(self): return AdminSerializer if self.request.user.is_staff else UserSerializer` | **Conditional `response_model`** | Different path operations OR check user role inside function | FastAPI: use two endpoints or if/else inside function |
| **`get_object()`** | `def get_object(self): obj = get_object_or_404(Book, pk=self.kwargs['pk'])` | **Manual DB fetch + HTTPException** | `book = db.query(Book).filter(Book.id == book_id).first(); if not book: raise HTTPException(404)` | |
| **`get_permissions()`** | `def get_permissions(self): if self.action == 'destroy': return [IsAdminUser()]` | **Per-endpoint dependency** | `@router.delete('/{id}', dependencies=[Depends(require_admin)])` | |

---

### 🔒 Authentication & Permissions

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Authentication (Token)** | `TokenAuthentication` | **OAuth2PasswordBearer** | `oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/token')` | FastAPI uses OAuth2 bearer tokens |
| **Authentication (JWT)** | `JWTAuthentication` (djangorestframework-simplejwt) | **`python-jose` / `PyJWT`** | `jwt.encode(payload, SECRET_KEY, algorithm='HS256')` | Manual JWT creation/validation in FastAPI |
| **Authentication (Session)** | `SessionAuthentication` | **Cookie-based auth** | `request.cookies.get('session')` + custom dependency | Uncommon in FastAPI |
| **Authentication (Basic)** | `BasicAuthentication` | **`HTTPBasic`** | `security = HTTPBasic()` + `HTTPBasicCredentials` | Built into FastAPI security module |
| **`request.user`** | Automatically populated by middleware | **`current_user = Depends(get_current_user_api)`** | `async def get_current_user_api(token: str = Depends(oauth2_scheme))` | Dependency Injection pattern |
| **`IsAuthenticated`** | `permission_classes = [IsAuthenticated]` | **`Depends(get_current_user_api)`** | `user: User = Depends(get_current_user_api)` in function signature | DI acts as the permission gate |
| **`IsAdminUser`** | `permission_classes = [IsAdminUser]` | **`Depends(require_admin)`** | `async def require_admin(user = Depends(get_current_user_api)): if not user.is_admin: raise HTTPException(403)` | |
| **`AllowAny`** | `permission_classes = [AllowAny]` | **No dependency needed** | Just don't add a `Depends(...)` for auth | Default behavior is open access |
| **`IsOwnerOrReadOnly`** | Custom permission class | **Custom dependency** | `def is_owner(item_id, user=Depends(get_current_user_api))` | |
| **`DjangoObjectPermissions`** | Built-in object-level perms | **Custom dependency with DB check** | Query DB inside dependency to check ownership | No built-in equivalent |
| **`permission_classes` (global)** | `DEFAULT_PERMISSION_CLASSES` in settings | **Global dependency** | `app = FastAPI(dependencies=[Depends(verify_token)])` | Applied to all routes |
| **`authentication_classes`** | `DEFAULT_AUTHENTICATION_CLASSES` | **Global / per-router dependency** | `router = APIRouter(dependencies=[Depends(oauth2_scheme)])` | |
| **RBAC** | `DjangoModelPermissions` / custom | **Role check in dependency** | `def require_role(role: str): ...` + `Depends(require_role('admin'))` | |
| **`OAuth2PasswordBearer`** | `TokenAuthentication` (DRF built-in) | **`OAuth2PasswordBearer`** | `oauth2_scheme = OAuth2PasswordBearer(tokenUrl='/auth/token')` | FastAPI-native pattern; Swagger UI shows login button automatically |
| **`OAuth2PasswordRequestForm`** | `request.data['username']` + `request.data['password']` | **`OAuth2PasswordRequestForm`** | `async def login(form_data: OAuth2PasswordRequestForm = Depends())` | Standard form-data login; used with `tokenUrl` |
| **Password hashing** | Django built-in `make_password()` / `check_password()` | **`passlib` + bcrypt** | `CryptContext(schemes=["bcrypt"]); pwd_context.hash(password)` | Install `passlib[bcrypt]` |
| **Token model** | `rest_framework.authtoken.models.Token` | **JWT payload** | `jwt.encode({"sub": user_id, "exp": ...}, SECRET_KEY)` | No DB-stored token; JWT is self-contained |

---

### 🗄️ Database & ORM

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **ORM Model** | `class Book(models.Model)` | **SQLAlchemy Model** | `class Book(Base): __tablename__ = 'books'` | FastAPI is ORM-agnostic; SQLAlchemy is most common |
| **Migrations** | `python manage.py makemigrations` + `migrate` | **Alembic** | `alembic revision --autogenerate` + `alembic upgrade head` | Alembic is the standard for SQLAlchemy |
| **QuerySet** | `Book.objects.all()` | **SQLAlchemy Query** | `db.query(Book).all()` (sync) / `await db.execute(select(Book))` (async) | |
| **`.filter()`** | `Book.objects.filter(author='Dan')` | **`.filter()` / `where()`** | `db.query(Book).filter(Book.author == 'Dan')` | |
| **`.get()` or 404** | `get_object_or_404(Book, pk=id)` | **Query + HTTPException** | `db.query(Book).filter(Book.id == id).first() or raise HTTPException(404)` | |
| **`.create()`** | `Book.objects.create(**data)` | **Instantiate + commit** | `book = Book(**data); db.add(book); db.commit()` | |
| **`.save()`** | `instance.save()` | **`db.commit()` + `db.refresh()`** | `db.commit(); db.refresh(instance)` | |
| **`.delete()`** | `instance.delete()` | **`db.delete()` + `db.commit()`** | `db.delete(instance); db.commit()` | |
| **Database session** | Django's implicit DB connection | **`Depends(get_db)`** | `def get_db(): yield SessionLocal()` as a dependency | Explicit session management |
| **`select_related` / `prefetch_related`** | Eager loading | **`joinedload` / `selectinload`** | `db.query(Book).options(joinedload(Book.author))` | SQLAlchemy options |
| **Transactions** | `with transaction.atomic():` | **`db.begin()` / try-except-rollback** | `async with db.begin():` (async) | |
| **Async ORM** | Django ORM is sync-only (async QuerySet in Django 4.1+) | **Async SQLAlchemy** | `AsyncSession` + `await db.execute(select(Model))` | Use `create_async_engine` + `asyncpg` driver |
| **Async session** | N/A | **`Depends(get_async_db)`** | `async def get_async_db(): async with AsyncSessionLocal() as session: yield session` | Fully non-blocking DB |
| **Async query** | `await Book.objects.all()` (Django 4.1+) | **`await db.execute(select(Book))`** | `result = await db.execute(select(Book)); result.scalars().all()` | SQLAlchemy 2.0 async syntax |
| **Connection pooling** | Django handles automatically | **`pool_size`, `max_overflow`** | `create_engine(url, pool_size=10, max_overflow=20)` | Explicit in SQLAlchemy |
| **Soft delete** | Custom manager / `is_deleted` field | **`is_deleted` field + query filter** | `db.query(Book).filter(Book.is_deleted == False).all()` | No built-in soft delete; implement manually |

---

### ⚡ Request Handling

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Path Parameter** | `def retrieve(self, request, pk=None)` | **Path param in function** | `@router.get('/{item_id}') async def get_item(item_id: int)` | Typed path params auto-validated |
| **Query Parameter** | `request.query_params.get('search')` | **Function argument** | `async def list_items(skip: int = 0, limit: int = 10)` | Declared as function args with defaults |
| **Request Body** | `request.data` → deserialized by serializer | **Pydantic model arg** | `async def create(item: ItemIn)` | FastAPI auto-parses JSON body |
| **Form Data** | `request.data` (form) | **`Form(...)`** | `from fastapi import Form; async def login(username: str = Form(...))` | |
| **File Upload** | `request.FILES` / `FileField` in serializer | **`UploadFile`** | `async def upload(file: UploadFile = File(...))` | |
| **Request Headers** | `request.headers.get('X-Custom')` | **`Header(...)`** | `async def endpoint(x_custom: str = Header(None))` | Auto-converted `_` → `-` |
| **`request.user`** | Auto-populated | **`Depends(get_current_user_api)`** | Injected via dependency | |
| **`request.method`** | `request.method` | **No need** | Determined by decorator `@router.get/post` | |
| **`request.META`** | `request.META['REMOTE_ADDR']` | **`request.client.host`** | `from fastapi import Request; request.client.host` | |
| **Cookies** | `request.COOKIES.get('key')` | **`Cookie(...)`** | `async def endpoint(session: str = Cookie(None))` | |

---

### 📤 Response Handling

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Response** | `return Response(data, status=200)` | **Return a dict / Pydantic model** | `return {'id': 1, 'name': 'Book'}` or `return BookOut(...)` | FastAPI auto-serializes return value |
| **HTTP Status Code** | `status.HTTP_201_CREATED` | **`status_code=201` on decorator** | `@router.post('/', status_code=status.HTTP_201_CREATED)` | |
| **`JSONResponse`** | `from rest_framework.response import Response` | **`from fastapi.responses import JSONResponse`** | `return JSONResponse(content={...}, status_code=200)` | |
| **`Response` with headers** | `response['X-Header'] = 'value'` | **`Response` object** | `response.headers['X-Header'] = 'value'` via `Response` param | |
| **Custom exception** | `raise APIException(detail='msg')` | **`raise HTTPException`** | `raise HTTPException(status_code=400, detail='msg')` | |
| **Global exception handler** | `EXCEPTION_HANDLER` in settings | **`@app.exception_handler(ExcType)`** | `@app.exception_handler(ValueError) async def handler(req, exc)` | |
| **Pagination response** | `PageNumberPagination` wraps data | **Manual / `fastapi-pagination`** | `from fastapi_pagination import Page, paginate` | Use `fastapi-pagination` lib |
| **`response_model` filtering** | `fields` on serializer | **`response_model=ItemOut`** | Pydantic model fields define what is returned | Extra fields are automatically excluded |
| **`StreamingHttpResponse`** | `from django.http import StreamingHttpResponse` | **`StreamingResponse`** | `from fastapi.responses import StreamingResponse; return StreamingResponse(gen(), media_type='text/csv')` | Stream large files without loading into memory |
| **`FileResponse`** | `from django.http import FileResponse` | **`FileResponse`** | `from fastapi.responses import FileResponse; return FileResponse('file.pdf')` | Serve a file directly |
| **Content-Disposition (download)** | `response['Content-Disposition'] = 'attachment; filename="file.csv"'` | **Response headers** | `return Response(..., headers={"Content-Disposition": "attachment; filename=file.csv"})` | Force browser download |
| **Redirect** | `from django.shortcuts import redirect` | **`RedirectResponse`** | `from fastapi.responses import RedirectResponse; return RedirectResponse(url='/new')` | HTTP redirect |
| **HTML Response** | `render(request, 'template.html', ctx)` | **`HTMLResponse`** | `from fastapi.responses import HTMLResponse; return HTMLResponse(content='<h1>Hi</h1>')` | Return raw HTML |

---

### 🛠️ Middleware, Settings & Config

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Middleware** | `MIDDLEWARE` list in `settings.py` | **`app.add_middleware()`** | `app.add_middleware(CORSMiddleware, allow_origins=['*'])` | ASGI middleware |
| **CORS** | `django-cors-headers` + `CORS_ALLOWED_ORIGINS` | **`CORSMiddleware`** | `from fastapi.middleware.cors import CORSMiddleware` | Built-in FastAPI |
| **Settings / Config** | `settings.py` + `os.environ` | **Pydantic `BaseSettings`** | `class Settings(BaseSettings): db_url: str = Field(...)` | Auto-reads `.env` files |
| **`DEBUG` mode** | `DEBUG = True` in settings | **`ENV=development` env var** | `settings.debug: bool` in Pydantic settings | |
| **`SECRET_KEY`** | `SECRET_KEY = '...'` | **`settings.secret_key`** | Loaded from `.env` via `BaseSettings` | |
| **`INSTALLED_APPS`** | Register apps | **No equivalent** | FastAPI has no app registration; use `include_router` | |
| **`DATABASES`** | DB config dict in settings | **`DATABASE_URL` env var** | `DATABASE_URL = settings.database_url` | |
| **Logging** | `LOGGING` dict in settings | **`logging` module** | `logging.basicConfig()` or `loguru` | |
| **Static files** | `python manage.py collectstatic` | **`StaticFiles` mount** | `app.mount('/static', StaticFiles(directory='static'))` | |
| **GZip compression** | `django.middleware.gzip.GZipMiddleware` | **`GZipMiddleware`** | `from fastapi.middleware.gzip import GZipMiddleware; app.add_middleware(GZipMiddleware, minimum_size=1000)` | Auto-compress large responses |
| **Trusted Host** | `django.middleware.common.CommonMiddleware` | **`TrustedHostMiddleware`** | `app.add_middleware(TrustedHostMiddleware, allowed_hosts=["example.com"])` | Reject fake host headers |
| **Custom middleware** | `class MyMiddleware: def __call__(self, request, get_response)` | **`@app.middleware("http")`** | `@app.middleware("http") async def my_mw(request: Request, call_next): ...` | ASGI middleware wraps every request |
| **`process_request` / `process_response`** | Overridden in custom middleware class | **`@app.middleware("http")` before/after `call_next`** | Code before `call_next` = `process_request`; code after = `process_response` | Same pattern, different syntax |
| **`@lru_cache()` for settings** | Django settings loaded once automatically | **`@lru_cache()` on `get_settings()`** | `@lru_cache() def get_settings(): return Settings()` | Prevents re-reading `.env` on every request |

---

### 🧪 Testing

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Test Client** | `from rest_framework.test import APIClient` | **`from fastapi.testclient import TestClient`** | `client = TestClient(app)` | Both wrap HTTP calls |
| **Test Case class** | `class BookTests(APITestCase)` | **Plain function + `pytest`** | `def test_get_books(client):` | FastAPI tests are plain pytest functions |
| **`client.get()`** | `self.client.get('/api/books/')` | **`client.get('/books/')`** | `response = client.get('/books/')` | |
| **Authentication in tests** | `self.client.force_authenticate(user=user)` | **Override dependency** | `app.dependency_overrides[get_current_user_api] = lambda: mock_user` | DI override is very powerful |
| **Fixtures** | `setUp()` / `setUpTestData()` | **`pytest` fixtures** | `@pytest.fixture def db_session():` | `conftest.py` for shared fixtures |
| **Async tests** | Limited | **`pytest-asyncio`** | `@pytest.mark.asyncio async def test_endpoint():` | |
| **Factory** | `factory_boy` | **`factory_boy` or manual** | `UserFactory.create()` | Same library works |

---

### 🔄 Advanced Features

| DRF Concept | DRF Code / Class | FastAPI Equivalent | FastAPI Code / Class | Notes |
|---|---|---|---|---|
| **Pagination (general)** | `PageNumberPagination`, `CursorPagination` | **`fastapi-pagination`** | `from fastapi_pagination import Page; @router.get('/', response_model=Page[ItemOut])` | Install `fastapi-pagination` |
| **`pagination_class`** | `pagination_class = PageNumberPagination` | **`fastapi-pagination` or manual** | `page: int = 1, per_page: int = 10` → compute `offset = (page-1)*per_page` | |
| **`PageNumberPagination`** | `page_size = 10` in class | **`page` + `per_page` query params** | `page: int = 1, per_page: int = 10` + `db.query(...).offset(skip).limit(per_page)` | Manual offset/limit |
| **`LimitOffsetPagination`** | `LimitOffsetPagination` | **`skip` + `limit` query params** | `skip: int = 0, limit: int = 10` → `db.query(...).offset(skip).limit(limit)` | Most common FastAPI pattern |
| **`CursorPagination`** | `CursorPagination` (for real-time feeds) | **Cursor query param** | `cursor: Optional[int] = None` → `query.filter(Model.id < cursor).limit(n)` | For infinite scroll / real-time feeds |
| **Filtering / Search** | `django-filter` + `SearchFilter` | **Query parameters** | `async def list(search: str = None, category: str = None)` | Manual filtering in FastAPI |
| **`filter_backends`** | `filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]` | **No equivalent — use query params** | Declare `search: str = Query(None)`, `order: str = Query('id')` as function args | FastAPI is explicit; no magic filter backends |
| **`filterset_fields`** | `filterset_fields = ['author', 'category']` | **Query param per field** | `author: str = Query(None), category: str = Query(None)` | Or use `fastapi-filter` library |
| **`search_fields`** | `search_fields = ['title', 'author']` | **Manual `.contains()` / `.ilike()` filter** | `query.filter(Book.title.ilike(f'%{search}%'))` | SQLAlchemy `.ilike()` is case-insensitive |
| **`ordering_fields`** | `ordering_fields = ['created_at', 'title']` | **`order_by` query param** | `query.order_by(getattr(Book, order_by, Book.id))` | |
| **Ordering (descending)** | `?ordering=-created_at` | **Prefix `-` convention or param** | `order_dir: str = 'asc'` → `query.order_by(col.desc() if order_dir=='desc' else col)` | |
| **Throttling / Rate Limiting** | `UserRateThrottle`, `AnonRateThrottle` | **`SlowAPI`** | `from slowapi import Limiter; @limiter.limit('5/minute')` | |
| **`throttle_classes`** | `throttle_classes = [UserRateThrottle]` | **`@limiter.limit('100/hour')`** | `@router.get('/') @limiter.limit('100/hour') async def endpoint(request: Request)` | Per-route rate limit |
| **Versioning** | `URLPathVersioning`, `NamespaceVersioning` | **URL prefix** | `app.include_router(v1_router, prefix='/api/v1')` | |
| **Background Tasks** | `Celery` | **`BackgroundTasks`** (simple) / `Celery` (heavy) | `async def endpoint(bg: BackgroundTasks): bg.add_task(send_email, ...)` | |
| **WebSockets** | `django-channels` (separate package) | **Built-in** | `@app.websocket('/ws') async def ws(websocket: WebSocket)` | FastAPI has native WebSocket |
| **Server-Sent Events (SSE)** | `django-eventstream` (3rd party) | **`StreamingResponse` + generator** | `return StreamingResponse(event_gen(), media_type='text/event-stream')` | Push real-time updates without WebSocket |
| **Calling external APIs** | `requests.get('https://...')` (sync) | **`httpx.AsyncClient`** | `async with httpx.AsyncClient() as c: resp = await c.get('https://...')` | Use `httpx` for async-compatible HTTP calls |
| **Shared HTTP client** | `requests.Session()` | **`app.state.http_client`** | Init `httpx.AsyncClient()` in lifespan; access via `request.app.state.http_client` | Reuse one client for performance (avoid reconnects) |
| **Signals** | `post_save`, `pre_delete` | **SQLAlchemy ORM events** | `@event.listens_for(Book, 'after_insert') def on_insert(mapper, conn, target)` | |
| **`post_save.connect()`** | `post_save.connect(handler, sender=Model)` | **SQLAlchemy `@event.listens_for`** | `@event.listens_for(Book, 'after_insert') def on_insert(...)` | |
| **Django Admin** | `admin.site.register(Model)` | **`SQLAdmin`** (3rd party) | `from sqladmin import Admin, ModelView` | Install `sqladmin` |
| **Caching** | `cache.set()` / `cache_page()` | **`redis` + manual** | `await redis_client.setex(key, ttl, json.dumps(value))` | Use `redis.asyncio` for async |
| **Redis cache invalidation** | `cache.delete('key')` | **`await redis_client.delete(key)`** | Call on update/delete endpoints | |
| **API Documentation** | Browsable API (DRF built-in) | **Swagger UI + ReDoc (auto-generated)** | `/docs` and `/redoc` available by default | FastAPI generates from type hints automatically |
| **`contenttypes` / `GenericForeignKey`** | Django content types framework | **No equivalent** | Use polymorphic SQLAlchemy or manual approach | |
| **`Celery` integration** | `CELERY_*` in settings | **Celery config + `asyncio` bridge** | Same Celery; call via `asyncio.get_event_loop().run_in_executor()` | |
| **Startup / Shutdown hooks** | `AppConfig.ready()` | **Lifespan context manager** | `@asynccontextmanager async def lifespan(app): yield` | FastAPI >= 0.93 |
| **Dependency Injection** | No built-in DI | **Core feature** | `def endpoint(service: MyService = Depends(get_service))` | DRF uses manual instantiation; FastAPI has a powerful DI system |
| **Repository pattern** | No built-in — custom manager | **Repository class** | `class UserRepository: def get_by_id(self, id): return db.query(User).filter(User.id==id).first()` | Separates DB queries from business logic |
| **Service layer pattern** | No built-in | **Service class** | `class UserService: def register(self, ...): validate → hash → repo.create()` | Separates business rules from HTTP/DB layers |
| **ASGI vs WSGI** | WSGI → `gunicorn myapp.wsgi` | **ASGI → `uvicorn main:app`** | `uvicorn main:app --workers 4` or `gunicorn -k uvicorn.workers.UvicornWorker` | FastAPI REQUIRES ASGI server |
| **GraphQL** | `graphene-django` (3rd party) | **`Strawberry` / `Ariadne`** | `import strawberry; @strawberry.type class Query: ...` | Both 3rd party; Strawberry is most popular with FastAPI |

---

> 📌 **Key Takeaway:** In FastAPI, **Pydantic models replace DRF Serializers** for both input validation and output serialization. **Dependency Injection (`Depends`)** replaces DRF's permission classes, authentication classes, and serializer context. **`APIRouter`** replaces DRF Routers + ViewSets.

---

## Django REST Framework Overview

### Key Characteristics

- **Type:** Full-featured REST API framework built on top of Django
- **Philosophy:** "Convention over Configuration" + batteries-included
- **Synchronous:** Synchronous by default (async support added in recent versions)
- **Database:** Tightly coupled with Django ORM
- **Admin Interface:** Built-in Django admin for CRUD operations
- **Community:** Large, mature ecosystem

### Core Components

#### 1. **Serializers**
- Validate input data
- Transform data for output
- Handle nested relationships
- Perform object-level validation

#### 2. **Views**
- Handle HTTP requests and responses
- Implement business logic
- Support both function-based and class-based approaches
- Built-in convenience for pagination, filtering, ordering

#### 3. **ViewSets**
- Combine common operations (CRUD) into a single class
- Router automatically generates URLs
- Reduce boilerplate code

#### 4. **Permissions**
- `IsAuthenticated`
- `IsAdminUser`
- `AllowAny`
- `DjangoObjectPermissions`
- Custom permission classes

#### 5. **Authentication**
- `TokenAuthentication`
- `BasicAuthentication`
- `SessionAuthentication`
- `JWTAuthentication` (via 3rd party)
- Custom authentication schemes

#### 6. **Built-in Features**
- Pagination
- Filtering
- Searching
- Ordering
- Throttling/Rate limiting
- Versioning
- Documentation (browsable API)

### Advantages
✅ Complete solution (no need to wire things together)  
✅ Excellent documentation and large community  
✅ Built-in admin interface  
✅ Mature and battle-tested  
✅ Great for monolithic applications  
✅ Strong permission system  
✅ Easy to prototype  

### Disadvantages
❌ Slower than async alternatives  
❌ Heavier than needed for simple APIs  
❌ Learning curve is moderate  
❌ Coupled to Django framework  
❌ Less suitable for microservices  
❌ WSGI-based (synchronous)  

---

## FastAPI Newcomer Essentials

> 📌 This section covers everything a complete beginner needs **before** building a real FastAPI project. Read this carefully — these are the building blocks every FastAPI developer uses daily.

---

### 🚀 Getting Started: Installation and First Project

**THEORY: How do you actually start using FastAPI?**

Before writing any code, you need to install FastAPI and an ASGI server called **Uvicorn**. Think of Uvicorn as the engine that runs your FastAPI app — FastAPI is the blueprint, Uvicorn is the engine that brings it to life.

**Step 1: Create a virtual environment**
```bash
# A virtual environment keeps your project's packages isolated
# (like a separate room for each project's tools)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

**Step 2: Install FastAPI and Uvicorn**
```bash
pip install fastapi uvicorn[standard]

# What you just installed:
# fastapi         → The framework itself
# uvicorn         → The ASGI server (runs your app)
# [standard]      → Includes helpful extras (websocket support, etc.)
```

**Step 3: Create your first file — `main.py`**
```python
# main.py — This is ALL you need to start!
from fastapi import FastAPI

app = FastAPI()           # Create the FastAPI app instance

@app.get("/")             # Decorator: handle GET requests to "/"
async def root():
    return {"message": "Hello World!"}

@app.get("/hello/{name}")  # Path parameter
async def greet(name: str):
    return {"message": f"Hello {name}!"}
```

**Step 4: Run your app**
```bash
uvicorn main:app --reload

# Breaking this down:
# main      → the file name (main.py)
# app       → the FastAPI instance inside main.py
# --reload  → auto-restart when you change code (development only!)
```

**Step 5: Test it**
```
Open browser at:
http://127.0.0.1:8000          → See "Hello World!"
http://127.0.0.1:8000/hello/John  → See "Hello John!"
http://127.0.0.1:8000/docs     → Interactive API documentation (FREE!)
http://127.0.0.1:8000/redoc    → Alternative documentation
```

**Real Life Analogy:**
- `main.py` = your restaurant's recipe book
- `uvicorn` = the kitchen that cooks and serves the food
- `--reload` = chef automatically re-reads recipe book when it changes

---

### ⚡ Async/Await Explained (CRITICAL for FastAPI)

**THEORY: What is Async/Await and why does FastAPI use it?**

This is the MOST IMPORTANT concept to understand in FastAPI. Django is **synchronous** (does one thing at a time). FastAPI is **asynchronous** (can do many things at the same time).

**Synchronous (Django way) — One at a time:**
```
Request 1 arrives → Process (3 seconds) → Done
Request 2 arrives → WAIT for Request 1 → Process → Done
Request 3 arrives → WAIT for Request 2 → WAIT for Request 1 → Process → Done

Total time for 3 requests = 9 seconds 😱
```

**Asynchronous (FastAPI way) — Many at once:**
```
Request 1 arrives → Start processing...
Request 2 arrives → Start processing... (while Request 1 waits for DB)
Request 3 arrives → Start processing... (while others wait)
All 3 finish within 3 seconds! ✓

Total time for 3 requests = 3 seconds 🚀
```

**Real Life Analogy:**
- **Synchronous (bad waiter):** Takes Order 1 → Goes to kitchen → Waits → Returns → Then takes Order 2
- **Asynchronous (good waiter):** Takes Order 1 → Tells kitchen → Takes Order 2 → Tells kitchen → Takes Order 3 → Brings all food when ready!

**The `async` and `await` Keywords:**
```python
# async def = "This function CAN do async operations"
async def my_function():
    pass

# await = "Pause here and let others run while waiting"
async def fetch_data():
    result = await some_slow_database_call()  # ← "I'll wait here, but let others run!"
    return result
```

**When to use `async def` vs `def`:**
```python
# Use async def when your function:
# 1. Calls async database (SQLAlchemy async, Tortoise ORM)
# 2. Calls external APIs with httpx
# 3. Does file I/O with aiofiles
# 4. Uses await anywhere inside

@app.get("/users/")
async def list_users(db: AsyncSession = Depends(get_async_db)):
    users = await db.execute(select(User))  # ← async DB call
    return users.scalars().all()

# Use regular def when:
# 1. Doing CPU-intensive work
# 2. Using synchronous libraries (regular SQLAlchemy sync)
# 3. No async operations needed
# FastAPI runs sync def in a thread pool automatically!

@app.get("/compute/")
def heavy_computation():
    result = some_cpu_heavy_task()  # ← sync, FastAPI handles it
    return result
```

**IMPORTANT — Both work in FastAPI!**
```python
# Both of these work! FastAPI handles both sync and async
@app.get("/sync-route/")
def sync_example():           # Regular function
    return {"type": "sync"}

@app.get("/async-route/")
async def async_example():    # Async function
    return {"type": "async"}
```

**Key Takeaway:**
> Use `async def` when calling async databases or external APIs.
> Use regular `def` for simple operations or CPU-heavy code.
> FastAPI handles BOTH automatically!

---

### 📁 Project Structure and APIRouter

**THEORY: Why do you need APIRouter?**

As your project grows, you can't put everything in one `main.py` file. Imagine 100 endpoints all in one file — it would be impossible to read!

**APIRouter** lets you split your routes across multiple files, just like Django's `urls.py` per app.

**Small project (everything in main.py):**
```python
# main.py - OK for 5 endpoints, terrible for 50!
@app.get("/users/")
@app.post("/users/")
@app.get("/books/")
@app.post("/books/")
@app.get("/orders/")
# ... 45 more endpoints...
```

**Large project (split with APIRouter):**
```
my_project/
├── main.py              ← Entry point (imports all routers)
├── routers/
│   ├── __init__.py
│   ├── users.py         ← All /users/ endpoints
│   ├── books.py         ← All /books/ endpoints
│   └── orders.py        ← All /orders/ endpoints
├── models/
│   ├── __init__.py
│   └── schemas.py       ← Pydantic models
├── database/
│   ├── __init__.py
│   ├── connection.py    ← DB setup
│   └── db_models.py     ← SQLAlchemy models
├── dependencies.py      ← Shared dependencies (get_db, get_current_user_api)
└── config.py            ← App settings
```

**Step 1: Create a router file (`routers/users.py`)**
```python
# routers/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..dependencies import get_db
from ..models.schemas import UserCreate, UserResponse

# Create a router — like a mini-app for users
router = APIRouter(
    prefix="/users",          # All routes start with /users
    tags=["Users"],           # Group in documentation
    responses={404: {"description": "Not found"}}
)

@router.get("/")              # This becomes GET /users/
async def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@router.get("/{user_id}")     # This becomes GET /users/{user_id}
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/")             # This becomes POST /users/
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
```

**Step 2: Create another router (`routers/books.py`)**
```python
# routers/books.py
from fastapi import APIRouter

router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/")              # GET /books/
async def list_books():
    return []

@router.post("/")             # POST /books/
async def create_book():
    return {}
```

**Step 3: Include routers in `main.py`**
```python
# main.py
from fastapi import FastAPI
from routers import users, books, orders

app = FastAPI()

# Include all routers — like Django's include() in urls.py!
app.include_router(users.router)
app.include_router(books.router)
app.include_router(orders.router)

@app.get("/")
async def root():
    return {"message": "API is running!"}
```

**Result:**
```
GET  /users/          → list_users()
GET  /users/{id}      → get_user()
POST /users/          → create_user()
GET  /books/          → list_books()
POST /books/          → create_book()
All automatically in /docs!
```

**Real Life Analogy:**
- `main.py` = Restaurant manager
- Each `router` = Different department (kitchen, bar, reception)
- `include_router` = Manager assigns departments their areas

---

### ❗ HTTPException and Custom Error Handling

**THEORY: What is HTTPException?**

When something goes wrong, you need to tell the client WHAT went wrong. `HTTPException` is the standard way to return error responses in FastAPI.

**Without error handling:**
```python
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    user = db.get(user_id)
    return user  # If user is None, returns null — confusing!
```

**With HTTPException:**
```python
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    user = db.get(user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
    return user
# Client gets: {"detail": "User not found"} with 404 status code
```

**Common HTTPException patterns:**
```python
from fastapi import HTTPException, status

# 404 - Not Found
raise HTTPException(status_code=404, detail="Item not found")

# 400 - Bad Request
raise HTTPException(status_code=400, detail="Invalid input data")

# 401 - Unauthorized (not logged in)
raise HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Not authenticated",
    headers={"WWW-Authenticate": "Bearer"}  # Add extra headers too!
)

# 403 - Forbidden (logged in but no permission)
raise HTTPException(status_code=403, detail="Not enough permissions")

# 409 - Conflict (e.g., email already exists)
raise HTTPException(status_code=409, detail="Email already registered")

# 422 - Unprocessable Entity (validation error, auto-raised by FastAPI)
# 500 - Internal Server Error (auto-raised when your code crashes)
```

**Custom Exception Handlers — Global Error Handling:**
```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()

# Create a custom exception class
class DatabaseError(Exception):
    def __init__(self, message: str):
        self.message = message

# Register a handler for it
@app.exception_handler(DatabaseError)
async def database_error_handler(request: Request, exc: DatabaseError):
    return JSONResponse(
        status_code=503,
        content={"detail": f"Database error: {exc.message}"}
    )

# Now anywhere in your code:
@app.get("/data/")
async def get_data():
    try:
        result = db.query(...)
    except Exception as e:
        raise DatabaseError(f"Query failed: {e}")  # ← Uses custom handler!
    return result
```

**Override Default Validation Error (422):**
```python
from fastapi.exceptions import RequestValidationError

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # Custom 422 response format
    return JSONResponse(
        status_code=422,
        content={
            "message": "Validation failed",
            "errors": exc.errors()
        }
    )
```

---

### 🔧 Middleware in FastAPI

**THEORY: What is Middleware?**

Middleware is code that runs on EVERY request and response, like a checkpoint. Think of it as a filter that every single request passes through before reaching your endpoint, and every response passes through before going back to the client.

```
Client → [Middleware 1] → [Middleware 2] → Your Endpoint
Client ← [Middleware 1] ← [Middleware 2] ← Your Endpoint
```

**Real Life Analogy:**
Like airport security checkpoints:
- Every passenger (request) passes through EVERY checkpoint (middleware)
- Checkpoints run in order
- Each checkpoint can approve, modify, or reject

**Common Middleware Uses:**
- Logging every request
- Adding security headers
- Measuring request time
- Checking authentication
- Adding CORS headers
- Compressing responses

**Creating Custom Middleware:**
```python
from fastapi import FastAPI, Request
import time

app = FastAPI()

# Middleware 1: Logging + Timing
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()

    # Code here runs BEFORE the endpoint
    print(f"→ {request.method} {request.url}")

    response = await call_next(request)  # ← Call the actual endpoint

    # Code here runs AFTER the endpoint
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    print(f"← Response: {response.status_code} in {process_time:.3f}s")

    return response

# Middleware 2: Add security headers
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

**Middleware execution order:**
```
Request arrives:
  → add_security_headers (before call_next)
    → log_requests (before call_next)
      → Your endpoint runs
    ← log_requests (after call_next)
  ← add_security_headers (after call_next)
Response sent
```

**Built-in Middleware (just add them):**
```python
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

# CORS
app.add_middleware(CORSMiddleware, allow_origins=["*"])

# Gzip compression (auto-compress large responses)
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Trusted hosts (security - reject fake host headers)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["example.com"])
```

---

### ⚙️ Environment Variables and Settings (Pydantic BaseSettings)

**THEORY: What are Settings and why do you need them?**

Every real application has configuration that changes between environments:
- Development: `DEBUG=True`, local database
- Staging: `DEBUG=False`, staging database
- Production: `DEBUG=False`, production database, secret keys

**NEVER hardcode these in your code:**
```python
# ❌ WRONG - Never do this!
DATABASE_URL = "postgresql://user:password@localhost/mydb"
SECRET_KEY = "super-secret-key-12345"
DEBUG = True
```

**Instead, use environment variables with Pydantic Settings:**
```python
# ✅ CORRECT - Use Pydantic BaseSettings!
# config.py
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # App settings
    app_name: str = "My FastAPI App"
    debug: bool = False
    
    # Database
    database_url: str = "sqlite:///./test.db"
    
    # Security
    secret_key: str = "changeme-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # External services
    sendgrid_api_key: str = ""
    aws_bucket_name: str = ""
    
    class Config:
        env_file = ".env"  # Load from .env file automatically!

@lru_cache()  # Only create settings once (cached)
def get_settings():
    return Settings()
```

**Create a `.env` file (NEVER commit to git!):**
```bash
# .env
APP_NAME="My Production App"
DEBUG=false
DATABASE_URL=postgresql://user:password@localhost/mydb
SECRET_KEY=your-super-secret-key-here-at-least-32-chars
SENDGRID_API_KEY=SG.xxxxxxxxxxxxx
AWS_BUCKET_NAME=my-production-bucket
```

**Add `.env` to `.gitignore`:**
```
# .gitignore
.env
.env.*
!.env.example
```

**Use settings throughout your app:**
```python
# main.py
from fastapi import FastAPI, Depends
from config import Settings, get_settings

app = FastAPI()

@app.get("/info")
async def app_info(settings: Settings = Depends(get_settings)):
    return {
        "app_name": settings.app_name,
        "debug": settings.debug
    }

# database.py
from config import get_settings

settings = get_settings()
engine = create_engine(settings.database_url)

# security.py
from config import get_settings

settings = get_settings()
SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
```

**Why `@lru_cache()`?**

Without cache: Every request creates new Settings() and reads the `.env` file (slow!)
With cache: Settings() created ONCE, reused forever (fast!)

---

### 🔷 Optional, Union, and Advanced Pydantic Types

**THEORY: What are Optional and Union types?**

In real APIs, not every field is required. Some fields are optional! Python's `Optional` and `Union` types let you express this clearly.

**Optional Fields (field might or might not be present):**

```python
from validations import BaseModel
from typing import Optional


class UserProfile(BaseModel):
    name: str  # REQUIRED - must always be present
    email: str  # REQUIRED - must always be present
    bio: Optional[str] = None  # OPTIONAL - can be missing
    age: Optional[int] = None  # OPTIONAL - can be missing
    website: Optional[str] = None  # OPTIONAL - can be missing

# ✅ VALID: {"name": "John", "email": "john@test.com"}
# ✅ VALID: {"name": "John", "email": "j@t.com", "bio": "Developer"}
# ❌ INVALID: {"email": "john@test.com"}  ← name is missing!
```

**Union Types (field can be one of several types):**
```python
from typing import Union

class Response(BaseModel):
    data: Union[str, int, list]    # data can be string, int, OR list
    status: Union[str, None]       # same as Optional[str]

# Python 3.10+ shorthand:
class Response(BaseModel):
    data: str | int | list         # Same as Union[str, int, list]
    status: str | None = None      # Same as Optional[str] = None
```

**List and Dict types:**
```python
from typing import List, Dict

class Order(BaseModel):
    items: List[str]               # List of strings
    quantities: Dict[str, int]     # Dictionary: string keys, int values
    tags: List[int] = []           # Optional list, defaults to empty

# ✅ VALID: {"items": ["apple", "banana"], "quantities": {"apple": 2, "banana": 3}}
```

**Common Pydantic types for real-world data:**

```python
from validations import BaseModel, EmailStr, HttpUrl
from datetime import datetime, date
from typing import Optional
from uuid import UUID


class User(BaseModel):
    id: UUID  # Unique ID (auto-generated)
    email: EmailStr  # Validated email format
    website: Optional[HttpUrl] = None  # Validated URL
    created_at: datetime  # Datetime object
    birthday: Optional[date] = None  # Date only (no time)
    is_active: bool = True  # Boolean with default
```

**`model_validator` for cross-field validation (Pydantic v2):**

```python
from validations import BaseModel, model_validator


class DateRange(BaseModel):
    start_date: date
    end_date: date

    @model_validator(mode='after')
    def check_dates(self):
        if self.start_date >= self.end_date:
            raise ValueError('end_date must be after start_date')
        return self
```

---

### 📨 Request Headers and Form Data

**THEORY: Reading Request Headers**

Headers carry metadata about the request — like the browser type, authorization token, language preference, etc.

```python
from fastapi import Header, HTTPException
from typing import Optional

@app.get("/items/")
async def read_items(user_agent: Optional[str] = Header(None)):
    # FastAPI automatically reads the "User-Agent" header
    return {"User-Agent": user_agent}

@app.get("/secure/")
async def secure_endpoint(
    x_api_key: str = Header(...),           # Required header X-Api-Key
    accept_language: str = Header("en")     # Optional with default
):
    if x_api_key != "valid-key":
        raise HTTPException(status_code=403, detail="Invalid API key")
    return {"language": accept_language}
```

**Note:** FastAPI converts header names automatically:
- Python: `user_agent` → Header: `User-Agent`
- Python: `x_api_key` → Header: `X-Api-Key`

**THEORY: Handling Form Data**

HTML forms send data differently from JSON. FastAPI handles both!

```python
from fastapi import Form

# HTML form data (application/x-www-form-urlencoded)
@app.post("/login/")
async def login(
    username: str = Form(...),    # Required form field
    password: str = Form(...)     # Required form field
):
    # Form data, NOT JSON body
    return {"username": username}

# Mixed: File upload + Form fields
@app.post("/upload-profile/")
async def upload_profile(
    username: str = Form(...),
    profile_pic: UploadFile = File(...)
):
    return {
        "username": username,
        "filename": profile_pic.filename
    }
```

**JSON vs Form — key difference:**
```
JSON body:     Content-Type: application/json
               {"username": "john", "password": "secret"}

Form data:     Content-Type: application/x-www-form-urlencoded
               username=john&password=secret
```

**When to use Form:**
- HTML `<form>` submissions
- OAuth2 login endpoint (standard requires form data)
- File upload with metadata

---

### 🔄 Lifespan Events (Startup and Shutdown)

**THEORY: What are Lifespan Events?**

Lifespan events let you run code when your app **starts** and when it **stops**. This is critical for:
- Creating database connections when app starts
- Closing connections when app stops
- Loading ML models on startup
- Cleaning up resources on shutdown

**Modern way (Lifespan context manager — FastAPI 0.93+):**
```python
from fastapi import FastAPI
from contextlib import asynccontextmanager

# Define what happens on startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    # ===== STARTUP CODE (runs once when app starts) =====
    print("🚀 Application starting up...")
    
    # Connect to database
    await database.connect()
    
    # Load ML model
    app.state.ml_model = load_model("model.pkl")
    
    # Create initial cache connection
    app.state.redis = await create_redis_connection()
    
    print("✅ All services connected!")
    
    yield  # ← App is running here (handles requests)
    
    # ===== SHUTDOWN CODE (runs once when app stops) =====
    print("🛑 Application shutting down...")
    
    # Disconnect from database
    await database.disconnect()
    
    # Close cache connection
    await app.state.redis.close()
    
    print("✅ All services disconnected cleanly!")

# Pass lifespan to FastAPI
app = FastAPI(lifespan=lifespan)

# Now your routes can use app.state values
@app.get("/predict/")
async def predict(data: str, request: Request):
    model = request.app.state.ml_model   # ← Access loaded model
    result = model.predict(data)
    return {"prediction": result}
```

**Real Life Analogy:**
- **Startup** = Opening a restaurant (unlock doors, turn on lights, prep kitchen)
- **Running** = Restaurant serving customers
- **Shutdown** = Closing restaurant (clean up, lock doors, turn off lights)

**What to do in lifespan:**
```
Startup ✅:
- Connect to databases
- Initialize connection pools
- Load ML models or large files
- Create scheduled jobs
- Warm up caches
- Log "application started"

Shutdown ✅:
- Close database connections
- Close HTTP client sessions
- Stop scheduled jobs
- Flush logs
- Save state if needed
- Log "application stopped cleanly"
```

---

### 🧪 Testing in FastAPI

**THEORY: Why and how to test FastAPI applications?**

Testing ensures your API works correctly and keeps working when you make changes. FastAPI makes testing very easy with its built-in `TestClient`.

**Install test dependencies:**
```bash
pip install pytest httpx
```

**Basic test structure:**
```python
# tests/test_main.py
from fastapi.testclient import TestClient
from main import app    # Import your FastAPI app

# Create test client — simulates HTTP requests without running a server
client = TestClient(app)

# Test a GET endpoint
def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World!"}

# Test a POST endpoint
def test_create_user():
    response = client.post(
        "/users/",
        json={"name": "John", "email": "john@example.com"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "John"
    assert "id" in data

# Test 404 response
def test_user_not_found():
    response = client.get("/users/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

# Test with authentication header
def test_protected_route():
    # Without token — should fail
    response = client.get("/protected/")
    assert response.status_code == 403

    # With token — should succeed
    response = client.get(
        "/protected/",
        headers={"Authorization": "Bearer valid-token"}
    )
    assert response.status_code == 200
```

**Using `conftest.py` for shared test setup:**
```python
# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app
from database.connection import Base, get_db

# Use an in-memory SQLite for testing (no real DB needed!)
TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine)

@pytest.fixture(scope="module")
def test_client():
    # Create test database tables
    Base.metadata.create_all(bind=engine)

    # Override the real DB dependency with test DB
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client  # ← Tests run here

    # Cleanup after all tests
    Base.metadata.drop_all(bind=engine)

# Use fixture in tests
def test_create_and_get_user(test_client):
    # Create user
    create_resp = test_client.post("/users/", json={"name": "Test User"})
    assert create_resp.status_code == 201
    user_id = create_resp.json()["id"]

    # Get user
    get_resp = test_client.get(f"/users/{user_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["name"] == "Test User"
```

**Run tests:**
```bash
pytest                        # Run all tests
pytest -v                     # Verbose output
pytest tests/test_users.py    # Run specific file
pytest -k "test_create"       # Run tests matching name pattern
pytest --cov=.                # Run with coverage report
```

---

### 🗃️ Database with SQLAlchemy — Step by Step

**THEORY: How do you connect FastAPI to a real database?**

FastAPI has no built-in ORM. The most common choice is **SQLAlchemy** — the same ORM used in many Python projects.

**Step 1: Install dependencies**
```bash
pip install sqlalchemy psycopg2-binary  # PostgreSQL
# OR
pip install sqlalchemy                  # SQLite (no extra driver needed)
```

**Step 2: Create database connection (`database/connection.py`)**
```python
# database/connection.py
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import get_settings

settings = get_settings()

# Create engine (connection to database)
engine = create_engine(
    settings.database_url,
    # Only needed for SQLite
    connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
)

# Session factory (creates DB sessions)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all ORM models
Base = declarative_base()

# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db        # Give session to endpoint
    finally:
        db.close()      # Always close, even if error!
```

**Step 3: Define ORM models (`database/db_models.py`)**
```python
# database/db_models.py
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .connection import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(200), unique=True, index=True, nullable=False)
    hashed_password = Column(String(200), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationship — one user has many books
    books = relationship("Book", back_populates="owner")

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"))

    # Relationship — each book belongs to one user
    owner = relationship("User", back_populates="books")
```

**Step 4: Create tables on startup (`main.py`)**
```python
# main.py
from fastapi import FastAPI
from database.connection import engine, Base
from database import db_models  # Import models so Base knows about them

# Create all tables (only if they don't exist!)
db_models.Base.metadata.create_all(bind=engine)

app = FastAPI()
```

**Step 5: Use in endpoints**
```python
# routers/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from database.db_models import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
async def list_users(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)        # ← Inject DB session
):
    return db.query(User).offset(skip).limit(limit).all()

@router.get("/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/", status_code=201)
async def create_user(user_data: UserCreate, db: Session = Depends(get_db)):
    # Check email not already used
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    # ← Refresh to get generated ID
    return new_user

@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return None     # 204 No Content
```

**Common SQLAlchemy queries:**
```python
# Get all
db.query(User).all()

# Get first match
db.query(User).filter(User.id == 5).first()

# Filter multiple conditions
db.query(User).filter(User.is_active == True, User.age > 18).all()

# Order and limit
db.query(User).order_by(User.created_at.desc()).limit(10).all()

# Count
db.query(User).filter(User.is_active == True).count()

# Update
user = db.query(User).filter(User.id == 5).first()
user.name = "New Name"
db.commit()

# Delete
user = db.query(User).filter(User.id == 5).first()
db.delete(user)
db.commit()
```

---

### 📋 Complete app.py Example (Putting It All Together)

This is a minimal but COMPLETE real-world FastAPI app using everything above:

```python
# main.py — Complete working example
from fastapi import FastAPI, Depends, HTTPException, Request, Form, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from validations import BaseModel, EmailStr
from typing import Optional, List
from contextlib import asynccontextmanager
import time

# ------- DATABASE SETUP -------
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./app.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class UserDB(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True)
    is_active = Column(Boolean, default=True)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ------- PYDANTIC SCHEMAS -------
class UserCreate(BaseModel):
    name: str
    email: EmailStr


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool

    class Config:
        from_attributes = True


# ------- LIFESPAN -------
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 App starting — creating DB tables...")
    Base.metadata.create_all(bind=engine)
    yield
    print("🛑 App shutting down...")


# ------- APP INSTANCE -------
app = FastAPI(title="My Complete API", version="1.0.0", lifespan=lifespan)

# ------- MIDDLEWARE -------
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    print(f"{request.method} {request.url.path} → {response.status_code} ({time.time() - start:.2f}s)")
    return response


# ------- ROUTES -------
@app.get("/")
async def root():
    return {"message": "API is running!"}


@app.get("/users/", response_model=List[UserResponse])
async def list_users(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return db.query(UserDB).offset(skip).limit(limit).all()


@app.post("/users/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(UserDB).filter(UserDB.email == user.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")
    new_user = UserDB(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserDB).filter(UserDB.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.delete("/users/{user_id}", status_code=204)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserDB).filter(UserDB.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()

# Run with: uvicorn main:app --reload
```

---

## FastAPI Overview

### Key Characteristics

- **Type:** Modern, fast, async-first API framework
- **Philosophy:** "Build fast APIs with simple code"
- **Asynchronous:** Async/await as first-class citizens
- **Database:** No built-in ORM (you choose)
- **Type Hints:** Required (Python 3.6+)
- **Auto-Documentation:** Automatic OpenAPI & Swagger UI
- **Lightweight:** Minimal dependencies

### Core Components

#### 1. **Pydantic Models**

**What is a Pydantic Model?**

A Pydantic model is a Python class that defines the structure and validation rules for your data. Think of it as a blueprint that tells FastAPI exactly what data your API should accept and return. It uses Python's type hints (annotations) to automatically validate incoming data before your code even sees it.

**Why Use Pydantic Models?**

Without Pydantic, you would need to manually write validation code for every piece of data:
```python
# WITHOUT Pydantic (manual validation - tedious!)
def create_user(data):
    if not isinstance(data.get('email'), str):
        raise ValueError("Email must be a string")
    if '@' not in data.get('email', ''):
        raise ValueError("Invalid email format")
    if not isinstance(data.get('age'), int):
        raise ValueError("Age must be an integer")
    if data.get('age') < 0:
        raise ValueError("Age cannot be negative")
    # ... more validation ...
```

With Pydantic, you declare it once and it's automatic:

```python
# WITH Pydantic (clean and automatic!)
from validations import BaseModel, EmailStr, Field


class User(BaseModel):
    email: EmailStr  # Automatically validates email format
    age: int = Field(ge=0)  # Age must be >= 0
```

**Core Pydantic Features:**

**1.1 Type Hints for Validation**

**THEORY: What are Type Hints?**

Imagine you have a toy box. Without labels, you might put dolls, cars, balls all mixed up. But with labels saying "this box is for dolls only," you prevent someone from putting a car in the doll box.

Type hints work the same way! They tell Python: "This variable should only hold THIS type of data." 

**How Type Hints Work:**
```
str         = Text/words
int         = Whole numbers (1, 2, 3, -5, 0)
float       = Decimal numbers (3.14, 2.5, -1.1)
bool        = True/False
```

When you write `title: str`, you're telling Python: "This field must be text, nothing else!"

**Why This Is Amazing:**
1. **Automatic checking** - Python checks BEFORE your code runs
2. **Clear errors** - If someone sends wrong type, they get helpful error message
3. **No manual checking** - You don't have to write `if not isinstance(...)`
4. **Code is readable** - Anyone reading your code knows what type each field should be

**Real Life Analogy:**
Think of a restaurant menu:
- Menu says: "Burger costs 5 dollars" (price must be a NUMBER)
- Menu says: "Burger name is Cheeseburger" (name must be TEXT)
- If customer pays with text ("five dollars" instead of 5), the restaurant rejects it!

Same thing happens in FastAPI - it rejects requests with wrong data types!

```python
from validations import BaseModel


class Book(BaseModel):
    title: str  # Must be a string
    pages: int  # Must be an integer
    rating: float  # Must be a float
    is_published: bool  # Must be True/False


# Usage in FastAPI
@app.post("/books/")
async def create_book(book: Book):
    # If you send something that doesn't match the type, 
    # FastAPI automatically rejects it with a clear error
    return book

# ✅ VALID request:
# POST /books/ with {"title": "Python", "pages": 350, "rating": 4.5, "is_published": true}

# ❌ INVALID request (will be rejected):
# POST /books/ with {"title": "Python", "pages": "350", ...}  # pages is string, not int
```

**1.2 Field Validation and Constraints**

**THEORY: What are Field Constraints?**

A constraint is a RULE. Think about rules in real life:
- Restaurant rule: "Must be 18 years old to order alcohol"
- Movie theater rule: "Movie is rated PG-13" 
- Bank rule: "Must have $100 minimum balance"

Field constraints work the same way! They're rules that data must follow.

**Common Constraints:**
- `min_length`: Text must be AT LEAST this long (like "password must be 8+ characters")
- `max_length`: Text can be AT MOST this long (like "username can't be longer than 50 characters")
- `gt` (greater than): Number must be bigger than this (like "age must be > 0")
- `ge` (greater or equal): Number must be at least this value (like "price must be >= 0")
- `lt` (less than): Number must be smaller than this
- `le` (less or equal): Number must be at most this value

**Why Constraints Are Important:**
1. **Prevents bad data** - Rejects data that doesn't make sense
2. **Business rules** - Enforces your requirements automatically
3. **No manual checking** - You don't have to write `if price < 0: raise error`
4. **Clear messages** - Users know exactly what went wrong

**Real Life Examples:**
- Store says: "Product name must be 3-100 characters" (not empty, not too long)
- Bank says: "Minimum balance must be >= $100" (no negative balance!)
- Hotel says: "Age must be >= 18 for adult booking"

Field() with constraints does exactly this!

```python
from validations import BaseModel, Field


class Product(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)  # Name between 3-100 chars
    price: float = Field(..., gt=0)  # Price must be > 0
    stock: int = Field(default=0, ge=0)  # Stock >= 0, defaults to 0
    description: str = Field(default="No description")  # Optional with default

# ✅ VALID: {"name": "Laptop", "price": 999.99, "stock": 5}
# ❌ INVALID: {"name": "PC", "price": 999.99}  # name too short (< 3)
# ❌ INVALID: {"name": "Laptop", "price": -100}  # price is negative
```

**1.3 Field Aliases for API Compatibility**

**THEORY: What is an Alias?**

An alias is a "DIFFERENT NAME" for something. Like:
- Your real name: "William" 
- Your alias/nickname: "Bill"
- People call you "Bill" but your real name is "William" - same person, different names!

**In FastAPI:**
- Your PYTHON code uses: `user_id` (snake_case - underscores)
- Your API expects: `userId` (camelCase - no underscores)
- Alias converts between them automatically!

**Why Do We Need This?**
Imagine two companies merge:
- Company A uses: `first_name` in their API
- Company B uses: `firstName` in their API
- Your Python code internally uses: `first_name`
- But customer says: "Send me data with `firstName`"

**Solution:** Use an alias!
- Internally (Python): `first_name`
- Externally (API): `firstName`
- Pydantic automatically converts!

**Real Life Analogy:**
Imagine a translator:
- English speaker says: "My name is John"
- Spanish speaker expects: "Mi nombre es Juan"
- Translator converts automatically without you doing anything

That's what aliases do - they translate between your code's names and your API's names!

**When To Use Aliases:**
1. Your API requires camelCase but Python uses snake_case
2. Your API uses old field names you want to support
3. Your database column names are different from API names
4. Customer provides API that uses different naming convention

```python
from validations import BaseModel, Field


class UserResponse(BaseModel):
    user_id: int = Field(..., alias="userId")  # Python uses snake_case internally
    first_name: str = Field(..., alias="firstName")

# Client sends: {"userId": 1, "firstName": "John"}
# Python receives: {"user_id": 1, "first_name": "John"}
# Automatic conversion happens! Perfect for APIs that require different naming
```

**1.4 Nested Models (Complex Data Structures)**

**THEORY: What are Nested Models?**

"Nested" means "something inside something else" like:
- Toy box inside a closet (closet contains toy box)
- Russian nesting dolls - small doll inside bigger doll inside even bigger doll
- Company has departments, and each department has teams

**In Pydantic:**
One model contains OTHER models inside it!

**Simple Example:**
```
User is like a PERSON
├── Person has a NAME (text)
├── Person has an AGE (number)
└── Person has an ADDRESS (which is itself a model!)
    ├── ADDRESS has STREET (text)
    ├── ADDRESS has CITY (text)
    └── ADDRESS has ZIP CODE (text)
```

**Why Use Nested Models?**
1. **Organization** - Groups related data together
2. **Reusability** - Use Address model in both User and Company
3. **Clarity** - Shows the structure clearly
4. **Validation** - Validates EVERYTHING, including nested data
5. **Readability** - Code is easier to understand

**Real Life Analogy:**
Imagine a FORM at a doctor's office:
```
PATIENT FORM
├── Name: John
├── Age: 30
└── Address (nested):
    ├── Street: 123 Main St
    ├── City: New York
    └── Zip: 10001
```

The form is like the main model (User).
The address section is nested inside it (Address model).

**With Pydantic:**
- If address is missing: ERROR
- If address has wrong info: ERROR
- If nested address is wrong format: ERROR
- Everything checked automatically, even deeply nested data!

```python
from validations import BaseModel
from typing import List


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class Contact(BaseModel):
    email: str
    phone: str


class User(BaseModel):
    name: str
    age: int
    address: Address  # Nested model
    contacts: List[Contact]  # List of nested models

# When you send this JSON:
# {
#   "name": "John",
#   "age": 30,
#   "address": {"street": "123 Main St", "city": "NYC", "zip_code": "10001"},
#   "contacts": [
#     {"email": "john@example.com", "phone": "555-1234"},
#     {"email": "john.work@example.com", "phone": "555-5678"}
#   ]
# }
# Pydantic validates EVERYTHING recursively!
```

**1.5 Custom Validators (Business Logic Validation)**

**THEORY: What are Custom Validators?**

Sometimes simple type and field checks aren't enough! You need CUSTOM RULES specific to YOUR BUSINESS.

**Examples of Business Rules:**
- Bank: "Password must have uppercase AND number AND special character"
- Store: "Age must be >= 18 for adult items"
- Social Media: "Username can't have spaces"
- Password: "Passwords must match"

**Built-in Checks Are Not Enough:**
- Type check: "Is it a string?" ✓ (only checks TYPE)
- Length check: "Is length > 8?" ✓ (only checks LENGTH)
- Custom validator: "Is it strong password?" ✓ (checks YOUR specific rules!)

**How Custom Validators Work:**
1. You write a function with `@validator` decorator
2. Function checks the data
3. If data is OK: return the data
4. If data is BAD: raise ValueError with error message

**Real Life Analogy:**
Imagine a bouncer at a club:
- Door says: "Must be 18+" (simple rule)
- Bouncer also checks: "Must have valid ID" (custom rule)
- Bouncer checks: "Can't be on banned list" (another custom rule)

Custom validators are like the bouncer - doing extra checks beyond basic rules!

**When To Use Custom Validators:**
1. When simple constraints aren't enough
2. When you need to compare multiple fields (e.g., passwords match)
3. When you have complex business logic (e.g., check if username is available)
4. When validation depends on external data (e.g., check if email already exists)

```python
from validations import BaseModel, validator


class RegistrationForm(BaseModel):
    username: str
    password: str
    password_confirm: str
    age: int

    @validator('username')
    def username_alphanumeric(cls, v):
        if not v.isalnum():
            raise ValueError('Username must be alphanumeric')
        return v

    @validator('password')
    def password_strong(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters')
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain uppercase letter')
        return v

    @validator('password_confirm')
    def passwords_match(cls, v, values):
        if v != values.get('password'):
            raise ValueError('Passwords do not match')
        return v

    @validator('age')
    def age_valid(cls, v):
        if v < 18:
            raise ValueError('Must be 18 or older')
        return v

# ❌ INVALID: {"username": "user@123", "password": "pass", "password_confirm": "pass", "age": 20}
#    - username contains @
#    - password too short
#    - password not strong enough
# ✅ VALID: {"username": "user123", "password": "StrongPass123", "password_confirm": "StrongPass123", "age": 25}
```

**How FastAPI Uses Pydantic:**
1. Request arrives with JSON
2. FastAPI passes it to Pydantic
3. Pydantic validates ALL fields automatically
4. If invalid: Returns 422 error with detailed info about what's wrong
5. If valid: Passes clean Python object to your function
6. Your function receives guaranteed valid data - no defensive coding needed!

---

#### 2. **Path Operations (Routes)**

**What is a Path Operation?**

A path operation is a way to handle HTTP requests to specific URL paths. It's the fundamental way you define your API endpoints in FastAPI. Each path operation is a function decorated with an HTTP method (GET, POST, PUT, DELETE, etc.).

**Why Path Operations?**

Traditional routing requires separate files and configuration:
```python
# Django approach (requires URL configuration file)
# urls.py
urlpatterns = [
    path('api/books/', BookListView.as_view(), name='book-list'),
]
# views.py
class BookListView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
```

FastAPI simplifies this - everything is in one place:
```python
# FastAPI approach (everything together)
@app.get("/api/books/")
async def list_books():
    return []
```

**2.1 Basic Path Operations**

**THEORY: What are HTTP Methods?**

HTTP Methods are like ACTIONS you can perform. Think of a library:
- **GET** = "Give me a book" (READ/RETRIEVE)
- **POST** = "Add a new book" (CREATE)
- **PUT** = "Replace this book completely" (UPDATE/REPLACE)
- **DELETE** = "Remove this book" (DELETE)
- **PATCH** = "Update just some parts of this book" (PARTIAL UPDATE)

**Key Difference Between PUT and PATCH:**
- **PUT**: Replace EVERYTHING (all fields)
  - Old: `{id: 1, name: "John", age: 30}`
  - Request: `{name: "Jane"}` 
  - Result: `{name: "Jane"}` (age is gone!)

- **PATCH**: Update ONLY what you send
  - Old: `{id: 1, name: "John", age: 30}`
  - Request: `{name: "Jane"}` 
  - Result: `{id: 1, name: "Jane", age: 30}` (age stays!)

**Real Life Analogy:**
Imagine a medical form:
- **GET** /patient/5: "Show me patient 5's info"
- **POST** /patient: "Create a new patient"
- **PUT** /patient/5: "Replace ALL of patient 5's info with new data"
- **PATCH** /patient/5: "Update ONLY the fields I'm sending (like just the phone number)"
- **DELETE** /patient/5: "Remove patient 5's record"

**When To Use Each:**
- Use **GET** when you just want to read/look at data
- Use **POST** when you want to create something new
- Use **PUT** when you want to completely replace something
- Use **PATCH** when you want to update just certain fields
- Use **DELETE** when you want to remove something

The `@app.get()`, `@app.post()` decorators tell FastAPI: "This function handles GET/POST requests to this URL!"

```python
from fastapi import FastAPI

app = FastAPI()

# GET: Retrieve data
@app.get("/books/")
async def list_books():
    """Get all books"""
    return [
        {"id": 1, "title": "Python Basics"},
        {"id": 2, "title": "Web Development"}
    ]

# POST: Create data
@app.post("/books/")
async def create_book(title: str):
    """Create a new book"""
    return {"id": 3, "title": title}

# PUT: Replace entire resource
@app.put("/books/{book_id}")
async def update_book(book_id: int, title: str):
    """Update a book"""
    return {"id": book_id, "title": title}

# DELETE: Remove data
@app.delete("/books/{book_id}")
async def delete_book(book_id: int):
    """Delete a book"""
    return {"message": f"Book {book_id} deleted"}

# PATCH: Partial update
@app.patch("/books/{book_id}")
async def partial_update(book_id: int, title: str = None):
    """Partially update a book"""
    return {"id": book_id, "title": title}
```

**2.2 Path Parameters (Dynamic URLs)**

**THEORY: What are Path Parameters?**

Path parameters are VARIABLES inside the URL path. They make URLs DYNAMIC (not fixed).

**Without Path Parameters (Static):**
```
/books/get_one
/books/get_another
/books/get_yet_another
```
You'd need a different URL for EVERY book! 😱

**With Path Parameters (Dynamic):**
```
/books/{book_id}
```
One URL pattern handles ALL books!
- `/books/1` → get book with ID 1
- `/books/5` → get book with ID 5  
- `/books/999` → get book with ID 999

**How Path Parameters Work:**
1. You put `{name}` in the URL path
2. FastAPI extracts that value from the URL
3. FastAPI converts it to the type you specified (int, str, etc.)
4. Passes it to your function as a parameter

**Real Life Analogy:**
Imagine a mailbox system:
- Static: One mailbox labeled "Book 1", another "Book 2", another "Book 3"
- Dynamic: ONE mailbox with slots, put any number and get that book!

**Type Checking in Path Parameters:**
```
/books/5 → 5 is converted to integer, works! ✓
/books/abc → "abc" can't be converted to integer, error! ✗
```

FastAPI automatically rejects invalid types!

**Multiple Path Parameters:**
You can have multiple variables:
- `/authors/{author_id}/books/{book_id}`
- `/users/{user_id}/posts/{post_id}/comments/{comment_id}`

FastAPI matches them all automatically!

```python
@app.get("/books/{book_id}")
async def get_book(book_id: int):
    # book_id is automatically extracted from URL and converted to int
    # GET /books/5 → book_id = 5 (integer)
    # GET /books/abc → Error 422 (not a valid integer)
    return {"id": book_id, "title": f"Book {book_id}"}

@app.get("/authors/{author_id}/books/{book_id}")
async def get_author_book(author_id: int, book_id: int):
    # Multiple path parameters work together
    # GET /authors/2/books/5 → author_id=2, book_id=5
    return {"author_id": author_id, "book_id": book_id}
```

**2.3 Query Parameters**

**THEORY: What are Query Parameters?**

Query parameters are like FILTERS or OPTIONS you add to a URL. They come AFTER the `?` sign.

**Examples:**
- `https://google.com/search?q=python` → Filter: search for "python"
- `https://amazon.com/books?category=fiction&sort=price` → Filter by category AND sort by price
- `https://api.example.com/users?skip=10&limit=5` → Skip first 10, show 5

**Format:**
```
URL?parameter1=value1&parameter2=value2&parameter3=value3
         ↑                    ↑                    ↑
        starts with ?    separated by &     name=value format
```

**Difference: Path Parameters vs Query Parameters**

**Path Parameters** (REQUIRED):
- In the URL path: `/books/{book_id}`
- Must be provided
- For specific resources

**Query Parameters** (OPTIONAL):
- After `?`: `/books?skip=10&limit=5`
- Can have defaults
- For filtering, sorting, pagination

**Real Life Analogy:**
Imagine a restaurant menu:
- Path: `/restaurants/pizza-hut` (SPECIFIC restaurant - required)
- Query: `?category=vegetarian&price_max=10` (filters - optional)

The restaurant is REQUIRED (path), but filters are OPTIONAL (query)!

**Key Features:**
- All query parameters are OPTIONAL by default
- They have DEFAULT VALUES if not provided
- Multiple parameters separated by `&`
- FastAPI automatically converts types (string to int, etc.)

**Examples:**
- `/books?search=python` → Search for python books
- `/users?skip=0&limit=10` → Pagination (skip 0, show 10)
- `/products?category=electronics&min_price=100` → Filtering
- `/search?q=fastapi` → Google-like search

```python
# Query parameters are in the URL after ? sign
@app.get("/books/")
async def search_books(skip: int = 0, limit: int = 10, search: str = ""):
    # GET /books/?skip=0&limit=10&search=python
    # All are optional with defaults
    # skip: 0, limit: 10, search: "" (if not provided)
    return {"skip": skip, "limit": limit, "search": search}

@app.get("/products/")
async def list_products(
    category: str,  # Required (no default)
    min_price: float = 0,  # Optional
    max_price: float = 999999,  # Optional
    in_stock: bool = True  # Optional
):
    # GET /products/?category=electronics
    # GET /products/?category=electronics&min_price=100&max_price=500
    return {
        "category": category,
        "min_price": min_price,
        "max_price": max_price,
        "in_stock": in_stock
    }
```

**2.4 Request Body (Sending Complex Data)**

**THEORY: What is Request Body?**

Request body is like a FORM you send to the server with DETAILED INFORMATION.

**Path Parameters vs Query Parameters vs Body:**

**Path Parameter:** One specific piece of info (usually an ID)
- `/books/5` → "Give me book with ID 5"

**Query Parameters:** Multiple filters/options
- `/books?skip=10&limit=5` → "Skip 10, show 5"

**Request Body:** Detailed, complex data (usually for creating/updating)
- POST /books/ with `{title: "Python", author: "Guido", pages: 350}`
- "Create a new book with these complete details"

**When To Use Body:**
- Creating something (POST): Need all the details
- Updating something (PUT/PATCH): Need new values
- When data is too complex for URL parameters

**Real Life Analogy:**
Imagine ordering pizza:
- **Path:** `/pizza-hut` (which restaurant)
- **Query:** `?delivery=true&rating=4` (delivery option, filter by rating)
- **Body:** `{size: large, toppings: [cheese, pepperoni], address: 123 Main St}` (detailed order)

The request body is like the DETAILED ORDER FORM you fill out!

**How It Works:**
1. Client sends JSON in the message body
2. FastAPI receives it
3. FastAPI passes it to a Pydantic model
4. Pydantic validates everything
5. If valid: Your function gets clean Python object
6. If invalid: FastAPI returns error with details

**Key Point:**
You can combine PATH, QUERY, and BODY in one request!
```
POST /users/5/books?notify=true
Body: {title: "Python", author: "Guido"}
```
- `5` = path parameter
- `notify=true` = query parameter
- `{title: ...}` = request body

```python
from validations import BaseModel


class Book(BaseModel):
    title: str
    author: str
    pages: int
    published_year: int


@app.post("/books/")
async def create_book(book: Book):
    # Automatically accepts JSON body and validates against Book model
    # POST /books/
    # Body: {"title": "Python", "author": "Guido", "pages": 350, "published_year": 1990}
    return {"message": f"Created book: {book.title}", "book": book}


# Can also combine path params, query params, and body
@app.post("/users/{user_id}/books/")
async def add_book_to_user(
        user_id: int,  # From path
        book: Book,  # From body
        notify: bool = True  # From query
):
    return {
        "user_id": user_id,
        "book": book,
        "notify": notify
    }
```

**2.5 Response Models and Status Codes**

**THEORY: What are Response Models?**

Response models tell FastAPI: "When you send back a response, it MUST look like THIS."

**Why Response Models?**
1. **Validation** - Ensures response has correct structure
2. **Filtering** - Only send fields you want (hide internal fields)
3. **Documentation** - Automatically documents what client will receive
4. **Safety** - Don't accidentally expose internal data

**Real Life Analogy:**
Imagine a restaurant:
- Chef has SECRET RECIPE (internal field)
- Chef prepares: plate with food, sauce, garnish (response model)
- Customer receives: only the plate! Not the secret recipe!

Response model controls what customer sees!

**Status Codes:**

Status codes are 3-digit numbers that tell the client: "What happened?"

**Common Status Codes:**
- **200** = OK - Request succeeded! Everything worked
- **201** = Created - New resource successfully created!
- **204** = No Content - Success, but no data to return
- **400** = Bad Request - Client sent invalid data
- **401** = Unauthorized - Client not authenticated
- **403** = Forbidden - Client authenticated but no permission
- **404** = Not Found - Resource doesn't exist
- **500** = Server Error - Something broke on our side

**Real Life Analogy:**
Imagine mailing a letter:
- **200**: Letter delivered successfully ✓
- **201**: Letter delivered AND package created ✓
- **400**: Wrong address (your mistake)
- **404**: Address doesn't exist
- **500**: Mail truck broke (our mistake)

By default, FastAPI returns **200** for successful requests.
Use status code to tell the client: "What specifically happened?"

**Combining Response Model + Status Code:**
```
POST /books → 201 Created (with new book in response)
GET /books/5 → 200 OK (with book data in response)
DELETE /books/5 → 204 No Content (success, no data returned)
```

```python
from validations import BaseModel
from fastapi import status


class BookRequest(BaseModel):
    title: str
    author: str


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    created_at: str


@app.post("/books/", response_model=BookResponse, status_code=status.HTTP_201_CREATED)
async def create_book(book: BookRequest):
    # Status code 201 = Created (instead of default 200 OK)
    # response_model ensures response matches BookResponse structure
    # Even if function returns extra fields, they're filtered out
    return {
        "id": 123,
        "title": book.title,
        "author": book.author,
        "created_at": "2024-03-12T10:30:00",
        "internal_field": "secret"  # Filtered out by response_model
    }
```

**How Path Operations Work:**
1. Client makes HTTP request to URL path
2. FastAPI matches path to a path operation function
3. FastAPI extracts path params, query params, body
4. Validates everything against type hints and Pydantic models
5. If valid: Calls your function with clean data
6. If invalid: Returns 422 error immediately
7. Function returns response
8. FastAPI validates response against response_model
9. Response sent back to client

---

#### 3. **Dependency Injection**

**What is Dependency Injection?**

Dependency injection (DI) is a way to provide dependencies (things your function needs) automatically. Instead of creating them inside your function, you declare what you need, and the framework provides it.

**Why Use Dependency Injection?**

Without DI, you repeat code:
```python
# WITHOUT DI - Repetitive (bad!)
@app.get("/users/")
async def list_users():
    db = SessionLocal()  # Repeat in every function
    try:
        users = db.query(User).all()
        return users
    finally:
        db.close()  # Remember to clean up

@app.get("/users/{user_id}")
async def get_user(user_id: int):
    db = SessionLocal()  # Repeat again
    try:
        user = db.query(User).filter(User.id == user_id).first()
        return user
    finally:
        db.close()  # Remember to clean up

@app.post("/users/")
async def create_user(user: UserCreate):
    db = SessionLocal()  # Repeat again
    try:
        new_user = User(**user.dict())
        db.add(new_user)
        db.commit()
        return new_user
    finally:
        db.close()  # Remember to clean up (tedious!)
```

With DI, you declare once:
```python
# WITH DI - Clean and reusable!
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users/")
async def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@app.get("/users/{user_id}")
async def get_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(User).filter(User.id == user_id).first()

@app.post("/users/")
async def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(**user.dict())
    db.add(new_user)
    db.commit()
    return new_user
```

**3.1 Basic Dependencies**

**THEORY: What are Dependencies?**

A dependency is something your function NEEDS to do its job. Think of real life:
- A car DEPENDS ON: fuel, engine oil, tires
- A baker DEPENDS ON: flour, sugar, eggs
- A student DEPENDS ON: notebook, pen, textbook

In code:
- A function that fetches users DEPENDS ON: database connection
- A function that authenticates DEPENDS ON: user credentials
- A function that sends emails DEPENDS ON: email service

**Without Dependency Injection (Manual Way):**
```python
# You create everything manually in every function
def list_users():
    db = get_database()  # Manually get DB
    users = db.query(User).all()
    db.close()  # Manually close
    return users

def get_user(id):
    db = get_database()  # Repeat again!
    user = db.query(User).filter(User.id == id).first()
    db.close()  # Repeat again!
    return user
```

**With Dependency Injection (Clean Way):**
```python
# FastAPI PROVIDES the dependency automatically
def list_users(db: Session = Depends(get_db)):
    # No manual setup! Just use db
    return db.query(User).all()

def get_user(id: int, db: Session = Depends(get_db)):
    # No manual setup! Just use db
    return db.query(User).filter(User.id == id).first()
```

**How It Works:**
1. You define `common_parameters` function
2. In your endpoint, you say: `Depends(common_parameters)`
3. FastAPI CALLS that function FOR YOU
4. FastAPI gives you the RESULT
5. You use the result in your code

**Real Life Analogy:**
Imagine ordering food:
- **Without DI:** You go to farm for wheat, mill for flour, bakery for bread
- **With DI:** You ask restaurant, they bring you bread (they handled the dependencies!)

DI means: "You handle the dependencies, I'll just use the result!"

**Benefits:**
- No code repetition (write once, use everywhere)
- Automatic cleanup (FastAPI handles it)
- Easy to test (swap with fake dependency)
- Code is cleaner and easier to read

```python
from fastapi import Depends

# Define a dependency
def common_parameters(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

# Use the dependency
@app.get("/items/")
async def read_items(commons: dict = Depends(common_parameters)):
    # commons automatically gets {"skip": 0, "limit": 10} or provided values
    # GET /items/?skip=5&limit=20 → commons = {"skip": 5, "limit": 20}
    return commons
```

**3.2 Database Dependencies**

**THEORY: What is a Database Dependency?**

Database dependency is the most common use of DI! It handles:
1. Opening database connection
2. Giving it to your function
3. Closing the connection (cleanup)

**The Problem Without DI:**
```python
# Without DI - tedious and error-prone!
@app.get("/users/")
async def list_users():
    db = SessionLocal()  # ← Open
    try:
        users = db.query(User).all()
        return users
    finally:
        db.close()  # ← Close (must remember!)

@app.get("/users/{id}")
async def get_user(id: int):
    db = SessionLocal()  # ← Repeat opening
    try:
        user = db.query(User).filter(User.id == id).first()
        return user
    finally:
        db.close()  # ← Repeat closing
```

This is REPETITIVE and ERROR-PRONE (what if you forget `db.close()`?)!

**The Solution With DI:**
```python
# With DI - clean and automatic!
def get_db():
    db = SessionLocal()
    try:
        yield db  # Give database to function
    finally:
        db.close()  # Auto cleanup

@app.get("/users/")
async def list_users(db: Session = Depends(get_db)):
    # Don't worry about opening/closing!
    # DI handles it automatically
    return db.query(User).all()

@app.get("/users/{id}")
async def get_user(id: int, db: Session = Depends(get_db)):
    # Don't worry about opening/closing!
    # DI handles it automatically
    return db.query(User).filter(User.id == id).first()
```

**How `yield` Works:**
- `yield` = "Give this to the function"
- Code before `yield` = setup (open DB)
- Code after `yield` = cleanup (close DB)
- FastAPI calls code before `yield`
- FastAPI gives result to function
- After function finishes, FastAPI calls code after `yield`

**Real Life Analogy:**
Like a restaurant server:
1. You sit down
2. Server brings you menu and water (setup/before yield)
3. You order and eat (your function runs)
4. Server cleans up your table (cleanup/after yield)
5. You leave

The server handles setup and cleanup - you just focus on eating!

**Benefits:**
- Database automatically opens and closes
- No forgotten `.close()` calls
- Less code to write
- Same pattern works for any resource (files, connections, etc.)

```python
from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()
    try:
        yield db  # Provide the db
    finally:
        db.close()  # Clean up automatically

@app.get("/users/")
async def list_users(db: Session = Depends(get_db)):
    # FastAPI calls get_db(), gets db, passes to function
    # After function returns, FastAPI calls the finally block to close
    return db.query(User).all()
```

**3.3 Dependency Classes**

**THEORY: What are Dependency Classes?**

Instead of a function, you can use a CLASS as a dependency!

**When to Use Classes vs Functions:**
- **Functions:** Simple dependencies
- **Classes:** Complex dependencies with multiple steps/setup

**How Classes Work as Dependencies:**
1. FastAPI creates an instance of the class
2. Passes the instance to your function
3. All the class's methods and attributes are available

**Real Life Analogy:**
- **Function dependency:** A water bottle
- **Class dependency:** A fully equipped camping kit (tent, sleeping bag, stove, etc. all together)

With a class, you get a BUNDLE of related functionality!

**Class With Constructor:**
```python
class Pagination:
    def __init__(self, skip: int = 0, limit: int = 10):
        self.skip = skip
        self.limit = limit

# FastAPI calls:
# 1. pagination = Pagination(skip=0, limit=10)
# 2. Passes pagination to your function
```

**Benefits of Class Dependencies:**
1. Group related data together
2. More organized and readable
3. Can add methods to class
4. Can have multiple attributes
5. Easier to test (mock the class)

**When Classes Shine:**
- Configuration object (database config, API key settings, etc.)
- Pagination with calculated values
- Complex validation logic
- Dependencies with multiple related properties

```python
class User:
    def __init__(self, username: str):
        self.username = username

class CommonQueryParams:
    def __init__(self, skip: int = 0, limit: int = 10):
        self.skip = skip
        self.limit = limit

# Use class as dependency
@app.get("/items/")
async def read_items(commons: CommonQueryParams = Depends()):
    # FastAPI creates CommonQueryParams instance automatically
    return {"skip": commons.skip, "limit": commons.limit}
```

**3.4 Nested Dependencies**

**THEORY: What are Nested Dependencies?**

Nested dependencies = dependencies that DEPEND ON other dependencies!

It's like a CHAIN:
```
Admin Route
    ↓ depends on
Check Admin Permission
    ↓ depends on
Get Current User
    ↓ depends on
Verify Token
    ↓ depends on
Get Database
```

Each level depends on the one below!

**How It Works:**
1. Your endpoint needs: `check_admin` dependency
2. FastAPI looks at `check_admin`
3. `check_admin` needs: `get_current_user_api` dependency
4. FastAPI looks at `get_current_user_api`
5. `get_current_user_api` needs: `get_db` dependency
6. FastAPI looks at `get_db`
7. FastAPI resolves from BOTTOM UP!
8. Final result: Your function gets `admin` user already verified!

**Real Life Analogy:**
Imagine checking into a hotel:
```
Check into hotel
    ↓ requires
Valid reservation
    ↓ requires
Valid payment method
    ↓ requires
Valid ID
```

Each level validates the previous level!

**Benefits of Nested Dependencies:**
1. **Code organization:** Each function does one thing
2. **Reusability:** Each dependency used in many places
3. **Testing:** Easy to test each level separately
4. **Clarity:** Clear what each function does
5. **Security:** Multi-level validation (token → user → admin)

**Common Nesting Pattern:**
```
get_db()
    ↓
get_current_user_api(db)  ← needs database
    ↓
require_admin(user)   ← needs current user
    ↓
your_function(admin)  ← needs admin user
```

This is how you build SECURITY CHAINS - each level validates the previous!

```python
# Level 1 dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Level 2 dependency (depends on Level 1)
async def get_current_user_api(db: Session = Depends(get_db)):
    # get_db is automatically resolved
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        raise HTTPException(status_code=401)
    return user

# Level 3 dependency (depends on Level 2)
async def check_admin(user: User = Depends(get_current_user_api)):
    # get_current_user_api is automatically resolved
    if not user.is_admin:
        raise HTTPException(status_code=403)
    return user

# Use nested dependency
@app.delete("/users/{user_id}")
async def delete_user(user_id: int, admin: User = Depends(check_admin)):
    # Admin check and authentication automatically happen!
    return {"message": f"User {user_id} deleted by {admin.username}"}
```

**How Dependency Injection Works:**
1. Function declares what it needs with `Depends()`
2. FastAPI looks at the dependency function
3. FastAPI calls the dependency function
4. If dependency has its own Depends(), FastAPI resolves those first (recursion!)
5. FastAPI passes the result to your function
6. Your function gets clean data without knowing how it was created

---

#### 4. **Security**

**What is Security in FastAPI?**

Security in APIs means controlling who can access your endpoints and what they can do. FastAPI provides built-in tools to implement various authentication and authorization methods.

**Why Security Matters:**

Without security, anyone can access anything:
```python
# WITHOUT Security - Dangerous!
@app.get("/users/")
async def list_users():
    # Anyone, including hackers, can see all users
    return db.query(User).all()

@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    # Anyone can delete any user!
    db.query(User).filter(User.id == user_id).delete()
```

With security, you protect your endpoints:
```python
# WITH Security - Protected!
from fastapi.security import HTTPBearer

security = HTTPBearer()

@app.get("/users/")
async def list_users(token: HTTPAuthCredentials = Depends(security)):
    # Only authenticated users (with valid token) can see users
    verify_token(token.credentials)  # Validate token
    return db.query(User).all()

@app.delete("/users/{user_id}")
async def delete_user(user_id: int, user: User = Depends(get_current_user_api)):
    # Only authenticated users can delete
    # And only if they're admin
    if not user.is_admin:
        raise HTTPException(status_code=403)
    db.query(User).filter(User.id == user_id).delete()
```

**4.1 HTTP Basic Authentication**

**THEORY: What is HTTP Basic Auth?**

HTTP Basic Authentication is the SIMPLEST form of authentication:
1. Client sends: username + password
2. Server checks: "Do they match?"
3. If yes: Allow access
4. If no: Reject

**How It Works:**
```
Client: "I want to access this!"
Client: "My username is: admin"
Client: "My password is: secret123"
Server: "Let me check... yes, you're valid! ✓"
Server: "Here's your data!"
```

**Format:**
- Username and password are combined: `username:password`
- Encoded in Base64 (not encrypted, just encoded!)
- Sent in header: `Authorization: Basic base64(username:password)`

**Real Life Analogy:**
Like showing your ID at a bar:
1. You show your driver's license (username + password)
2. Bouncer checks it (server validates)
3. If valid: You enter
4. If invalid: You don't

**When To Use HTTP Basic Auth:**
1. Simple internal APIs
2. Testing/development
3. Simple authentication needs

**When NOT To Use:**
1. Production apps (sends credentials in header, not encrypted!)
2. Public APIs (too insecure)
3. When you need token-based auth (JWT)

**Security Note:**
Basic auth is NOT secure because:
- Password is in every request
- If someone intercepts: They see password!
- Use HTTPS to encrypt the connection!

```python
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi import HTTPException, status

security = HTTPBasic()

# Simple user database (in real app, use actual database)
users = {
    "admin": "secret123",
    "user": "password456"
}

@app.get("/protected/")
async def protected_route(credentials: HTTPBasicCredentials = Depends(security)):
    # Client sends: Authorization: Basic base64(username:password)
    correct_password = users.get(credentials.username)
    if not correct_password or correct_password != credentials.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    return {"message": f"Hello {credentials.username}"}

# Usage: curl -u admin:secret123 http://localhost:8000/protected/
```

**4.2 Bearer Token Authentication**

**THEORY: What is Bearer Token Auth?**

Bearer token auth is like a TICKET or PASS:
1. Client sends: username + password ONCE (to get a ticket)
2. Server gives back: a TOKEN (like a ticket)
3. Client uses: the TOKEN for future requests (instead of password!)
4. Server checks: "Is this token valid?"

**Why Use Tokens Instead of Passwords?**
- Password sent ONCE (secure)
- Token sent in future requests (password never leaves client again!)
- Token can EXPIRE (like a day pass)
- Token can be REVOKED (like canceling a ticket)

**How It Works:**
```
Step 1: Login (send password)
Client: "I want to login"
Client: "Username: admin, Password: secret"
Server: "Valid! Here's your token: abc123xyz"

Step 2: Use Token (never send password again!)
Client: "Give me data"
Client: "Authorization: Bearer abc123xyz"
Server: "Token is valid! Here's your data!"

Step 3: Use Token Again
Client: "Give me more data"
Client: "Authorization: Bearer abc123xyz"
Server: "Still valid! Here's more data!"

Step 4: Token Expires
Client: "Give me data"
Client: "Authorization: Bearer abc123xyz"
Server: "Token expired! Go login again!"
```

**Real Life Analogy:**
Like a concert ticket:
1. You buy a ticket (login with password)
2. You get a wristband (token)
3. At each station, show your wristband (not buy again!)
4. Wristband expires at end of day (token expires)

**Bearer Token Format:**
```
Authorization: Bearer <token>
              ↑      ↑
            type   actual token
```

**When To Use Bearer Tokens:**
1. Production applications
2. APIs that need security
3. Token-based authentication
4. Any app using JWT

```python
from fastapi.security import HTTPBearer, HTTPAuthCredentials

security = HTTPBearer()

valid_tokens = {"token123", "token456"}

@app.get("/data/")
async def get_data(credentials: HTTPAuthCredentials = Depends(security)):
    # Client sends: Authorization: Bearer token123
    if credentials.credentials not in valid_tokens:
        raise HTTPException(status_code=401, detail="Invalid token")
    return {"data": "secret information"}

# Usage: curl -H "Authorization: Bearer token123" http://localhost:8000/data/
```

**4.3 API Key Authentication**

**THEORY: What is API Key Auth?**

API Key is like a SECRET CODE that gives access to your service:
1. You generate a long, random code (API key)
2. You give it to authorized users
3. Users include it in every request
4. Server checks: "Is this a valid API key?"

**How It Works:**
```
Client: "I want to access your API"
Server: "Here's your API key: sk_live_abcd1234efgh5678"

Later:
Client: "Give me data"
Client: "X-API-Key: sk_live_abcd1234efgh5678"
Server: "Valid key! Here's your data!"

Different Client:
Attacker: "Give me data"
Attacker: "X-API-Key: wrong_key_12345"
Server: "Invalid key! Access denied!"
```

**Real Life Analogy:**
Like a house key:
- You have THE key (API key)
- Anyone with the key can enter
- Wrong key = door doesn't open
- You can give key to trusted people
- You can change the lock (revoke old key)

**API Key vs Bearer Token:**
- **API Key:** Static (same forever, until you revoke it)
- **Bearer Token:** Can expire (expires after X hours/days)

**When To Use API Keys:**
1. Service-to-service communication
2. Third-party integrations
3. Simple authentication
4. Public APIs with usage limits
5. Long-lived access (doesn't expire)

**Security Considerations:**
- Keep API key SECRET (like a password!)
- Rotate API keys regularly
- Revoke old keys
- Include API key in header (not in URL!)

```python
from fastapi.security import APIKeyHeader
from fastapi import HTTPException

api_key_header = APIKeyHeader(name="X-API-Key")

valid_keys = {"key123", "key456"}

@app.get("/api/data/")
async def get_api_data(api_key: str = Depends(api_key_header)):
    # Client sends: X-API-Key: key123
    if api_key not in valid_keys:
        raise HTTPException(status_code=403, detail="Invalid API key")
    return {"data": "API data"}

# Usage: curl -H "X-API-Key: key123" http://localhost:8000/api/data/
```

**4.4 JWT Token Authentication**

**THEORY: What is JWT?**

JWT = "JSON Web Token" - a special kind of token that contains DATA inside it!

**Regular Token:**
```
Token: abc123xyz
Server: "What does this mean? Let me look in the database..."
Server: "OK, this is user 5"
```

**JWT Token:**
```
Token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOjUsImV4cCI6MTY3MzAwMDAwMH0.signature
        ↑ Header (type and algorithm)
                                      ↑ Payload (data: user_id, expiry, etc.)
                                                                              ↑ Signature (proof it's real)
```

**Key Feature: JWT Contains Data!**
```
Inside the token:
- User ID: 5
- Expiration: 2024-12-31 at 10:00 PM
- Username: "admin"
- Permissions: ["read", "write"]
```

Server reads the token, sees all the data, NO database lookup needed!

**How JWT Works:**
```
Step 1: User logs in
Client: "Login with admin/secret"
Server: Creates JWT: `eyJhbGc...` (contains user_id, expires_at, etc.)
Server: Sends JWT to client

Step 2: User makes request
Client: "Authorization: Bearer eyJhbGc..."
Server: Decodes token (no database!)
Server: Reads: user_id=5, expires=2024-12-31
Server: Checks: Is token expired? Is signature valid?
Server: If valid: Allows request!
```

**Real Life Analogy:**
Like a CERTIFICATE:
- Regular token = Just a ticket (need to verify with issuer)
- JWT = Diploma with your info printed on it (no need to verify with school!)

Anyone can read the data (it's not encrypted), but can't FAKE it (signature proves it's real)!

**Benefits:**
1. No database lookup needed (faster!)
2. Contains user information
3. Can expire automatically
4. Works great for distributed systems
5. Stateless (server doesn't need to remember token)

**When To Use JWT:**
1. Production applications
2. Microservices (no shared database)
3. Mobile apps
4. Security-critical applications

**When NOT To Use JWT:**
1. When you need to revoke access immediately (JWT can't be "un-issued")
2. When tokens don't expire

```python
from fastapi import HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key-keep-safe"
ALGORITHM = "HS256"
security = HTTPBearer()

# Create a token
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=1)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# Verify a token
async def verify_token(credentials: HTTPAuthCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401)
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.post("/login/")
async def login(username: str, password: str):
    # Verify username/password
    if username == "admin" and password == "secret":
        token = create_access_token({"sub": username})
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.get("/protected/")
async def protected_route(user_id: str = Depends(verify_token)):
    # Only valid JWT tokens allowed
    return {"message": f"Hello {user_id}"}
```

**How Security Works:**
1. Client makes request with authentication info (header, token, etc.)
2. Dependency function validates the auth info
3. If invalid: Raises HTTPException (401, 403, etc.)
4. If valid: Returns user info or permission
5. Your function receives only authenticated requests

---

#### 5. **Built-in Features**

**5.1 Automatic API Documentation**

**THEORY: What is API Documentation?**

API documentation tells users: "Here's what your API does and how to use it"

**Examples of What to Document:**
- What endpoints exist? (`/users`, `/books`, etc.)
- What does each endpoint do? (Get users, create book, etc.)
- What data does each endpoint need? (parameters, body, etc.)
- What does each endpoint return? (response format)
- What errors can happen? (401, 404, 500, etc.)

**Without FastAPI (Manual Documentation):**
```
You need to write it yourself:

/users
- Method: GET
- Returns: List of users
  {
    "id": int,
    "name": str,
    "email": str
  }
- Parameters: skip (int), limit (int)

/users POST
- Method: POST
- Needs: User data
  {
    "name": str,
    "email": str
  }
- Returns: New user with ID
- Status: 201 Created

... repeat for every endpoint!
```

This is TEDIOUS and gets out of sync with code!

**With FastAPI (Automatic Documentation):**
```python
# That's it! Just write your code!
@app.get("/users/")
async def list_users(skip: int = 0, limit: int = 10):
    return users[skip:skip+limit]

# FastAPI automatically creates documentation!
# You GET:
# - Endpoint list
# - Method for each
# - Parameters (skip, limit)
# - Return type
# - Try it out (interactive testing!)
```

**How FastAPI Does It:**
1. Reads your code
2. Looks at type hints (`skip: int`)
3. Looks at Pydantic models
4. Generates OpenAPI spec (standard format)
5. Creates interactive UI (Swagger/ReDoc)

**Real Life Analogy:**
Like a restaurant menu:
- Manual: You write descriptions for every dish
- FastAPI: Menu automatically generates from your kitchen recipes!

**Three Documentation Views:**
- **Swagger UI** (`/docs`) - Interactive, test endpoints in browser
- **ReDoc** (`/redoc`) - Pretty, clean documentation
- **OpenAPI JSON** (`/openapi.json`) - Machine-readable spec

```python
# That's it! No extra configuration needed
app = FastAPI()

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

# Automatic documentation available at:
# - /docs (Swagger UI - interactive)
# - /redoc (ReDoc - pretty HTML)
# - /openapi.json (OpenAPI schema)
```

The documentation automatically shows:
- All endpoints and their paths
- Parameters (path, query, body)
- Request/response models
- Data types and validation
- Interactive "Try it out" button to test endpoints

**5.2 Type Checking and Validation**

**THEORY: What is Automatic Validation?**

Validation means: "Check if the data is correct before using it"

**Without Validation (Manual):**
```python
# You manually check every piece of data
def create_item(item_data):
    # Check name
    if not isinstance(item_data.get('name'), str):
        raise ValueError("name must be string")
    if len(item_data['name']) < 1:
        raise ValueError("name cannot be empty")
    
    # Check price
    if not isinstance(item_data.get('price'), (int, float)):
        raise ValueError("price must be number")
    if item_data['price'] <= 0:
        raise ValueError("price must be positive")
    
    # Check quantity
    if not isinstance(item_data.get('quantity'), int):
        raise ValueError("quantity must be integer")
    
    # ... more checks ...
    # This is tedious!
```

**With FastAPI (Automatic):**
```python
# FastAPI validates automatically!
@app.post("/items/")
async def create_item(item: Item):
    # If we get here, item is GUARANTEED to be valid!
    # No need to check anything!
    return item
```

**How FastAPI Validates:**
1. Client sends JSON
2. FastAPI passes to Pydantic
3. Pydantic checks types
4. Pydantic checks constraints
5. If invalid: Returns error immediately
6. If valid: Your function gets clean data

**Real Life Analogy:**
Like airport security:
- Without validation: You bring whatever into plane
- With validation: Security checks bags, no dangerous items get on plane!

**What Gets Validated:**
- Type correctness (is it really a number?)
- Required fields (is name present?)
- Constraints (price > 0?)
- Format (is email valid?)
- Nested data (address fields valid?)

**Error Response (Automatic):**
```json
{
  "detail": [
    {
      "loc": ["body", "price"],
      "msg": "ensure this value is greater than 0",
      "type": "value_error.number.not_gt",
      "ctx": {"limit_value": 0}
    }
  ]
}
```

Client knows EXACTLY what's wrong!

```python
from validations import BaseModel


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = None


@app.post("/items/")
async def create_item(item: Item):
    # Invalid requests are automatically rejected:
    # - Missing required fields: 422 error
    # - Wrong types: 422 error with clear message
    # - Constraints violated: 422 error
    return item
```

**5.3 WebSocket Support**

**THEORY: What is WebSocket?**

WebSocket is for TWO-WAY, REAL-TIME communication!

**Regular HTTP (Request-Response):**
```
Client: "Hey server, give me latest data"
Server: "Here's the data at 10:00 AM"
Client: "Thanks!" (waits for response)

10 minutes later...
Client: "Hey server, give me latest data AGAIN"
Server: "Here's the data at 10:10 AM"
Client: "Thanks!" (waits for response)
```

Client must keep asking for new data - server can't PUSH to client!

**WebSocket (Two-Way):**
```
Client: "Let's connect! Keep me updated!"
Server: "OK, connection open!"

(Anytime:)
Server: "New message arrived!"  ← Server SENDS without being asked!
Client: Receives it instantly!

Server: "Stock price changed to $100!"  ← Server PUSHES to client!
Client: Receives it in real-time!

Client: "Hello server!"
Server: "Got your message!"  ← Can respond back!
```

Server can send data ANYTIME without client asking!

**Real Life Analogy:**
- **HTTP:** Like mail - you send letter, wait for reply
- **WebSocket:** Like telephone - both can talk, both can interrupt, real-time conversation!

**When To Use WebSocket:**
1. Real-time applications
2. Chat applications
3. Live notifications
4. Stock tickers
5. Multiplayer games
6. Collaborative tools
7. Live updates

**Benefits of WebSocket:**
- Real-time communication
- Low latency (fast!)
- Two-way communication
- Persistent connection
- Efficient (not polling repeatedly)

**Example Scenarios:**
- Chat: Both users can send messages anytime
- Notifications: Server sends alerts in real-time
- Gaming: Multiple players update positions in real-time
- Dashboards: Server pushes live metrics to client

```python
@app.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"You said: {data}")
    except WebSocketDisconnect:
        pass
```

**5.4 Background Tasks**

**THEORY: What are Background Tasks?**

Background tasks run AFTER you send the response - user doesn't have to wait!

**Without Background Tasks:**
```
Client: "Send me an email"
Server: "OK, let me send email..."
Server: "Sending email... (30 seconds pass)"
Server: "Sent! Here's response"
Client: "Finally! Had to wait 30 seconds"
```

Client waits for email to be sent!

**With Background Tasks:**
```
Client: "Send me an email"
Server: "OK! Response sent immediately!"
Client: "Got response!" (no waiting!)
Server: (in background) "Now sending email..."
Server: (takes 30 seconds, client doesn't care)
Email delivered!
```

Client gets response instantly, email still gets sent!

**Real Life Analogy:**
- **Without:** You order coffee, wait while barista makes it, get coffee
- **With:** You order coffee, get receipt instantly, barista makes it while you wait elsewhere!

**Common Background Tasks:**
- Sending emails
- Sending SMS messages
- Logging to file
- Processing images
- Generating reports
- Uploading to cloud
- Database cleanup

**When To Use Background Tasks:**
1. When task is slow (email sending, image processing)
2. When client doesn't need to wait
3. When failure isn't critical
4. When you want better user experience

**Limitations:**
- If task fails, user doesn't know
- Task runs on SAME server (not distributed)
- For complex jobs, use Celery (message queue)

**Benefits:**
- Faster user experience (no waiting!)
- Better responsiveness
- Can handle slow operations
- Simple to implement

```python
from fastapi import BackgroundTasks

def send_email(email: str):
    print(f"Sending email to {email}")
    # Simulate email sending

@app.post("/send-notification/")
async def send_notification(email: str, background_tasks: BackgroundTasks):
    # Email is sent in background, response returns immediately
    background_tasks.add_task(send_email, email)
    return {"message": "Notification sent"}
```

**5.5 CORS (Cross-Origin Resource Sharing)**

**THEORY: What is CORS?**

CORS controls which EXTERNAL websites can call your API!

**Scenario Without CORS:**
```
Website A (example.com) tries to call API at api.example.com
Browser: "DENIED! You can't call another domain!"
```

Browsers block cross-domain requests for SECURITY!

**Why Block Cross-Domain Requests?**
Imagine attacker creates fake website:
```
hacker.com loads your API
hacker.com tricks you into visiting
hacker.com calls: DELETE /users/5 on your bank API
(if allowed, they could delete users!)
```

Browsers block this to PROTECT you!

**When You WANT Cross-Domain Requests:**
```
Your website: app.example.com
Your API: api.example.com
(Different domains, but both yours!)

JavaScript at app.example.com wants to call api.example.com
Browser: "DENIED! Different domain!"
You: "But it's my API! I want to allow it!"
```

**CORS Solution:**
```python
# Tell browser: "Allow these websites to call my API"
@app.middleware("http")
async def add_cors(request, call_next):
    response = call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "https://example.com"
    return response
```

Browser: "OK, example.com is allowed!"

**Real Life Analogy:**
Like a nightclub:
- Browser is the bouncer
- Your API is the club
- CORS says: "Only let these VIP guests in"

**Common CORS Settings:**
- `allow_origins` = Which websites can call
- `allow_methods` = GET, POST, DELETE, etc.
- `allow_headers` = What headers allowed
- `allow_credentials` = Can send cookies?

**When To Use CORS:**
1. Frontend and API on different domains
2. Third-party websites need access
3. Mobile apps calling your API
4. Public API for external developers

Allow requests from different domains:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://example.com", "https://app.example.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Now frontend at https://example.com can call your API
```

**5.6 File Uploads**

**THEORY: What are File Uploads?**

File uploads let users SEND FILES to your server!

**Common File Upload Scenarios:**
- Avatar/profile picture
- Resume/CV
- Document uploads
- Image galleries
- Video uploads
- CSV/Excel data
- Backup files

**How File Uploads Work:**
```
1. User selects file on computer
2. Browser sends file to server
3. Server receives file bytes
4. Server saves file somewhere (disk, cloud, etc.)
5. Server returns success response
```

**With FastAPI:**
```python
@app.post("/upload/")
async def upload_file(file: UploadFile):
    # Automatically handles file receiving!
    # file.filename = "photo.jpg"
    # file.content_type = "image/jpeg"
    # file.file = file bytes
    
    # Save to disk
    with open(f"saved_files/{file.filename}", "wb") as buffer:
        buffer.write(await file.read())
    
    return {"filename": file.filename}
```

**UploadFile Features:**
- `file.filename` = original filename
- `file.content_type` = file type (image/jpeg, etc.)
- `file.file` = actual file bytes
- `await file.read()` = get all bytes
- `await file.read(size)` = get specific amount

**Real Life Analogy:**
Like mailing a package:
1. You wrap package (file upload)
2. You mail it (send to server)
3. Post office receives (server receives)
4. Post office stores (save to disk/cloud)
5. You get confirmation (return response)

**Security Considerations:**
1. Validate filename (prevent path traversal)
2. Check file size (prevent DoS)
3. Check file type (prevent malware)
4. Store outside web root (prevent direct access)
5. Scan with antivirus (if critical)

**Multiple Files:**
```python
@app.post("/upload-multiple/")
async def upload_multiple(files: List[UploadFile]):
    # Upload multiple files at once!
    for file in files:
        # Process each file
```

Handle file uploads easily:
```python
from fastapi import File, UploadFile

@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()
    return {"filename": file.filename, "size": len(contents)}

# Upload with: curl -F "file=@myfile.txt" http://localhost:8000/upload/
```

**5.7 Streaming Responses**

**THEORY: What is Streaming?**

Streaming means sending data in CHUNKS, not all at once!

**Regular Response:**
```
Server reads file: 500 MB
Server loads entire file in memory
Server sends whole thing
Client receives 500 MB at once (or waits forever!)

Problem: Uses lots of memory!
```

**Streaming Response:**
```
Server reads file chunk 1: 1 MB
Server sends chunk 1
Client receives chunk 1
Client saves chunk 1

Server reads file chunk 2: 1 MB
Server sends chunk 2
Client receives chunk 2
Client saves chunk 2

...repeat...

Result: Uses little memory, client gets data continuously!
```

**Real Life Analogy:**
- **Regular:** You order pizza, wait for entire order, get 10 pizzas at once
- **Streaming:** Delivery guy brings pizzas one by one, you get first pizza immediately!

**When To Use Streaming:**
1. Large files (500 MB+)
2. Video/audio downloads
3. Real-time data (logs, metrics)
4. File generation (CSV, PDF)
5. When memory is limited

**Benefits:**
- Uses less memory
- Client gets data faster (progressive download)
- Server can serve larger files
- Better user experience

**How It Works:**
```python
def generate_data():
    for i in range(10):
        yield f"data {i}\n"  # ← yield sends one chunk at a time

# Server sends: "data 0\n"
# Client receives: "data 0\n"
# Server sends: "data 1\n"
# Client receives: "data 1\n"
# ... and so on
```

**Streaming Use Cases:**
- Large file downloads
- Log file streaming
- Video streaming
- Real-time data feeds
- CSV export with lots of rows
- Image processing pipeline

Send large files or real-time data:
```python
from fastapi.responses import StreamingResponse

@app.get("/download/")
async def download_file():
    def iterfile():
        with open("large_file.bin", mode="rb") as file:
            yield from file
    return StreamingResponse(iterfile(), media_type="application/octet-stream")
```

**5.8 Cookie Support**

**THEORY: What are Cookies?**

Cookies are SMALL FILES stored on client computer that are automatically sent with EVERY request!

**Why Use Cookies?**
Remember client information without asking every time!

**Without Cookies:**
```
Client: "Hi, I'm user 5"
Server: "OK, here's your data"
Server: "Please remember you're user 5"

Next request:
Client: "Hi server"
Server: "Who are you?"
Client: "Hi, I'm user 5 again"
Server: "OK, here's your data"

(have to say your ID every time!)
```

**With Cookies:**
```
Client: "Hi, I'm user 5"
Server: "OK! Here's your data. I'm saving a cookie on your computer"
Server sends: "Set-Cookie: user_id=5"
Browser saves cookie on disk

Next request:
Client browser automatically sends: "Cookie: user_id=5"
Server reads cookie: "Oh, you're user 5!"
Server: "Here's your data for user 5"

(automatically sent, no need to ask!)
```

**Real Life Analogy:**
- **Without cookies:** You call restaurant, say your order every time
- **With cookies:** You call restaurant, they see your number, know your usual order!

**Common Uses:**
- Session ID (remember logged in user)
- User preferences (dark mode, language)
- Shopping cart
- Tracking (analytics)
- Remember me (auto-login)

**Cookie Properties:**
- **Name:** identifier (e.g., "session_id")
- **Value:** data (e.g., "abc123xyz")
- **Expires:** when to delete (e.g., 7 days)
- **Path:** what URLs get this cookie
- **HttpOnly:** JavaScript can't access (security!)
- **Secure:** only send over HTTPS (security!)
- **SameSite:** prevent CSRF attacks

**Browser Behavior:**
1. Server sends: `Set-Cookie: user_id=5`
2. Browser saves cookie to disk
3. For EVERY future request to that domain, browser AUTOMATICALLY includes: `Cookie: user_id=5`
4. Server reads cookie from request

**Security Considerations:**
1. Never store passwords in cookies!
2. Use HttpOnly flag (prevent JavaScript theft)
3. Use Secure flag (only over HTTPS)
4. Set appropriate expiry
5. Use encrypted sessions (JWTs or signed cookies)

**Cookies vs Session IDs vs Tokens:**
- **Cookie:** File on client (auto-sent)
- **Session ID:** Stored in cookie, data on server
- **Token/JWT:** All data in token, sent in header

```python
from fastapi import Cookie

@app.get("/items/")
async def read_items(session_id: str = Cookie(None)):
    # Automatically extracts session_id from cookie
    return {"session_id": session_id}
```

### Advantages
✅ Very fast (async-first)  
✅ Minimal boilerplate  
✅ Excellent automatic documentation  
✅ Modern Python features (type hints, dataclasses)  
✅ Perfect for microservices  
✅ Easy to learn  
✅ Great for APIs-only projects  
✅ Built-in dependency injection  
✅ Native WebSocket support  
✅ Simple to deploy  

### Disadvantages
❌ No built-in admin interface  
❌ No built-in ORM  
❌ Smaller community (but growing fast)  
❌ Fewer third-party integrations  
❌ No built-in migrations system  
❌ Less suitable for traditional web apps  
❌ Fewer job opportunities (currently)  

---

## Side-by-Side Feature Comparison

### 1. Routing and URL Mapping

**Django REST Framework:**
```python
# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

**FastAPI:**
```python
# main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/api/books")
async def list_books():
    return []

@app.get("/api/books/{book_id}")
async def get_book(book_id: int):
    return {"id": book_id}
```

### 2. Request/Response Validation

**Django REST Framework:**
```python
from rest_framework import serializers

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'published_date']
        
    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Title too short")
        return value
```

**FastAPI:**

```python
from validations import BaseModel, Field, validator


class BookCreate(BaseModel):
    title: str = Field(..., min_length=3)
    author: str
    published_date: str

    @validator('title')
    def validate_title(cls, v):
        if len(v) < 3:
            raise ValueError('Title too short')
        return v
```

### 3. Authentication

**Django REST Framework:**
```python
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_books(request):
    user_books = Book.objects.filter(user=request.user)
    return Response(BookSerializer(user_books, many=True).data)
```

**FastAPI:**
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials

security = HTTPBearer()

async def verify_token(credentials: HTTPAuthCredentials = Depends(security)):
    if credentials.credentials != "valid_token":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return credentials.credentials

@app.get("/user/books")
async def get_user_books(token: str = Depends(verify_token)):
    # Fetch and return books
    return []
```

### 4. Database Operations

**Django REST Framework:**
```python
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        recent_books = Book.objects.order_by('-created_at')[:10]
        serializer = self.get_serializer(recent_books, many=True)
        return Response(serializer.data)
```

**FastAPI:**
```python
from sqlalchemy.orm import Session
from fastapi import Depends

@app.get("/books/recent")
async def get_recent_books(db: Session = Depends(get_db)):
    books = db.query(Book).order_by(Book.created_at.desc()).limit(10).all()
    return books
```

### 5. Permissions

**Django REST Framework:**
```python
from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class BookViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsOwner]
```

**FastAPI:**
```python
async def is_owner(user_id: int, resource_id: int, db: Session = Depends(get_db)):
    resource = db.query(Book).filter(Book.id == resource_id).first()
    if resource.owner_id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN)
    return True

@app.get("/books/{book_id}")
async def get_book(book_id: int, _: bool = Depends(is_owner)):
    return {"id": book_id}
```

### 6. Error Handling

**Django REST Framework:**
```python
from rest_framework.exceptions import ValidationError

class BookViewSet(viewsets.ModelViewSet):
    def perform_create(self, serializer):
        if some_condition:
            raise ValidationError("Invalid data")
        serializer.save()
```

**FastAPI:**
```python
from fastapi import HTTPException, status

@app.post("/books")
async def create_book(book: BookCreate):
    if some_condition:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid data"
        )
    return book
```

### 7. Pagination

**Django REST Framework:**
```python
from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class BookViewSet(viewsets.ModelViewSet):
    pagination_class = StandardResultsSetPagination
```

**FastAPI:**
```python
from fastapi import Query

@app.get("/books")
async def list_books(skip: int = Query(0), limit: int = Query(10)):
    return books[skip: skip + limit]

# Or use a model
class PaginatedResponse(BaseModel):
    items: List[Book]
    total: int
    skip: int
    limit: int
```

### 8. Filtering and Searching

**Django REST Framework:**
```python
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class BookViewSet(viewsets.ModelViewSet):
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['author', 'published_date']
    search_fields = ['title', 'author']
    ordering_fields = ['created_at', 'title']
```

**FastAPI:**
```python
from fastapi import Query

@app.get("/books")
async def list_books(
    author: str = Query(None),
    search: str = Query(None),
    order_by: str = Query("created_at"),
    db: Session = Depends(get_db)
):
    query = db.query(Book)
    if author:
        query = query.filter(Book.author == author)
    if search:
        query = query.filter(Book.title.contains(search))
    return query.order_by(order_by).all()
```

### 9. Testing

**Django REST Framework:**
```python
from rest_framework.test import APITestCase
from django.contrib.auth.models import User

class BookAPITestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user('testuser', 'test@example.com')
        self.client.force_authenticate(user=self.user)
    
    def test_list_books(self):
        response = self.client.get('/api/books/')
        self.assertEqual(response.status_code, 200)
```

**FastAPI:**
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_list_books():
    response = client.get("/api/books/")
    assert response.status_code == 200
```

### 10. Documentation

**Django REST Framework:**
- Browsable API (built-in)
- Manual OpenAPI schema generation (with drf-spectacular)
- Generated HTML documentation

**FastAPI:**
- Automatic Swagger UI at `/docs`
- Automatic ReDoc at `/redoc`
- Automatic OpenAPI schema at `/openapi.json`
- No extra configuration needed

---

## Complete FastAPI Learning Path

### Phase 1: Foundations (1-2 weeks)

#### 1.1 **Python Basics for FastAPI**
- ✅ Type hints (annotations)
- ✅ Decorators
- ✅ Async/await concepts
- ✅ Context managers
- ✅ Dataclasses

```python
# ✅ Type hints
name: str = "Alice"
age: int = 30
scores: list[int] = [95, 87]
info: dict[str, str] = {"city": "NYC"}

def greet(name: str) -> str:
    return f"Hello {name}"

# ✅ Decorators
from functools import wraps
def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log
def say_hello(): return "hello"

# ✅ Async/Await
import asyncio
async def fetch_user(id: int) -> dict:
    await asyncio.sleep(1)   # simulates DB call
    return {"id": id, "name": "Alice"}

# ✅ Context Manager
class DBConn:
    def __enter__(self): print("DB opened"); return self
    def __exit__(self, *args): print("DB closed")

with DBConn() as db:
    print("Using DB")

# ✅ Dataclasses
from dataclasses import dataclass, field
@dataclass
class User:
    id: int
    name: str
    tags: list[str] = field(default_factory=list)

user = User(id=1, name="Alice")
```

#### 1.2 **FastAPI Basics**
- ✅ Installation and setup
- ✅ Creating first endpoint
- ✅ Path parameters
- ✅ Query parameters
- ✅ Request body
- ✅ Response status codes
- ✅ Headers and cookies
- ✅ Default values

```python
# pip install "fastapi[standard]"
from fastapi import FastAPI, Header, Cookie, status
from validations import BaseModel

app = FastAPI()


# ✅ First endpoint
@app.get("/")
def root():
    return {"message": "Hello FastAPI!"}


# ✅ Path parameters
@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}


# ✅ Query parameters
@app.get("/items")
def list_items(skip: int = 0, limit: int = 10, search: str = None):
    return {"skip": skip, "limit": limit, "search": search}


# ✅ Request body
class Item(BaseModel):
    name: str
    price: float


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item):
    return item


# ✅ Headers & Cookies
@app.get("/info")
def info(user_agent: str = Header(None), session: str = Cookie(None)):
    return {"user_agent": user_agent, "session": session}


# ✅ Default values
@app.get("/products")
def products(category: str = "all", page: int = 1):
    return {"category": category, "page": page}
```

#### 1.3 **Pydantic Models**
- ✅ BaseModel basics
- ✅ Field types and validation
- ✅ Field aliases
- ✅ Nested models
- ✅ Lists and dictionaries
- ✅ Optional and Union types
- ✅ Default values
- ✅ Validators (@validator)
- ✅ Root validators
- ✅ Config classes

```python
from validations import BaseModel, Field, field_validator, model_validator
from typing import Optional, Union


# ✅ BaseModel + Field validation
class Product(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)
    code: str = Field(..., pattern=r"^[A-Z]{3}\d{3}$")


# ✅ Field alias
class Item(BaseModel):
    item_id: int = Field(..., alias="id")
    model_config = {"populate_by_name": True}


# ✅ Nested models
class Address(BaseModel):
    street: str
    city: str


class User(BaseModel):
    name: str
    address: Address  # nested model


# ✅ Optional / Union
class Profile(BaseModel):
    name: str
    bio: Optional[str] = None  # str or None
    age: Union[int, str] = "N/A"  # int or str


# ✅ field_validator
class SignUp(BaseModel):
    username: str
    age: int

    @field_validator("username")
    @classmethod
    def clean_name(cls, v):
        if not v.strip():
            raise ValueError("Username cannot be empty")
        return v.title()


# ✅ model_validator (root) — passwords match
class PasswordForm(BaseModel):
    password: str
    confirm: str

    @model_validator(mode="after")
    def check_match(self):
        if self.password != self.confirm:
            raise ValueError("Passwords do not match")
        return self


# ✅ Config class
class UserOut(BaseModel):
    id: int
    name: str
    model_config = {"from_attributes": True}  # allow ORM objects
```

#### 1.4 **Routing Fundamentals**
- ✅ Path operations
- ✅ HTTP methods (GET, POST, PUT, DELETE, PATCH)
- ✅ Multiple status codes
- ✅ Tags for organization
- ✅ Summary and description

```python
from fastapi import APIRouter, status

router = APIRouter(prefix="/users", tags=["Users"])

# ✅ All HTTP methods
@router.get("/",        summary="List users")
def list_users(): return []

@router.post("/",       status_code=status.HTTP_201_CREATED, summary="Create user")
def create_user(name: str): return {"name": name}

@router.put("/{id}",   summary="Full update")
def update_user(id: int, name: str): return {"id": id, "name": name}

@router.patch("/{id}", summary="Partial update")
def patch_user(id: int, name: str = None): return {"id": id, "name": name}

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete user")
def delete_user(id: int): pass

# Include router in main app
# app.include_router(router)
```

---

### Phase 2: Advanced Features (2-3 weeks)

#### 2.1 **Request & Response Handling**
- ✅ JSON request body
- ✅ Form data
- ✅ File uploads (single, multiple)
- ✅ Request headers
- ✅ Response headers
- ✅ Custom response models
- ✅ Response serialization
- ✅ Streaming responses
- ✅ File downloads

```python
from fastapi import Form, File, UploadFile
from fastapi.responses import StreamingResponse, FileResponse
from validations import BaseModel
from typing import List


# ✅ Form data
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    return {"username": username}


# ✅ File upload (single)
@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    content = await file.read()
    return {"filename": file.filename, "size": len(content)}


# ✅ Multiple file uploads
@app.post("/upload-many")
async def upload_many(files: List[UploadFile] = File(...)):
    return [{"filename": f.filename} for f in files]


# ✅ Custom response model (hides password)
class UserOut(BaseModel):
    id: int
    name: str


@app.get("/users", response_model=List[UserOut])
def list_users():
    return [{"id": 1, "name": "Alice", "password": "hidden"}]  # password stripped


# ✅ Streaming response
@app.get("/stream")
def stream():
    def generate():
        for i in range(5):
            yield f"chunk {i}\n"

    return StreamingResponse(generate(), media_type="text/plain")


# ✅ File download
@app.get("/download")
def download():
    return FileResponse("report.pdf", filename="my_report.pdf")
```

#### 2.2 **Dependency Injection**
- ✅ Basic dependencies
- ✅ Reusable dependencies
- ✅ Dependency classes
- ✅ Sub-dependencies
- ✅ Dependencies with yield (context managers)
- ✅ Global dependencies
- ✅ FastAPI Depends function
- ✅ Dependency caching

```python
from fastapi import Depends

# ✅ Basic dependency with yield
def get_db():
    db = {"conn": "fake_db"}
    try:
        yield db
    finally:
        print("DB closed")

@app.get("/items")
def get_items(db=Depends(get_db)):
    return db

# ✅ Dependency class (pagination)
class Pagination:
    def __init__(self, page: int = 1, size: int = 10):
        self.page = page
        self.size = size
        self.skip = (page - 1) * size

@app.get("/products")
def products(p: Pagination = Depends()):
    return {"page": p.page, "skip": p.skip}

# ✅ Sub-dependencies
def get_token(token: str = Header(...)):
    return token

def get_current_user_api(token: str = Depends(get_token)):
    return {"user": "Alice", "token": token}

@app.get("/me")
def me(user=Depends(get_current_user_api)):
    return user

# ✅ Global dependency (runs on every request)
async def log_request(request: Request):
    print(f"{request.method} {request.url}")

app = FastAPI(dependencies=[Depends(log_request)])
```

#### 2.3 **Error Handling**
- ✅ HTTPException
- ✅ Status codes
- ✅ Custom exception handlers
- ✅ Request validation errors
- ✅ Error response models
- ✅ Logging errors
- ✅ Exception handling middleware

```python
from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

# ✅ HTTPException
@app.get("/users/{id}")
def get_user(id: int):
    if id not in [1, 2, 3]:
        raise HTTPException(status_code=404, detail=f"User {id} not found")
    return {"id": id}

# ✅ Custom exception class + handler
class ItemNotFound(Exception):
    def __init__(self, item_id: int):
        self.item_id = item_id

@app.exception_handler(ItemNotFound)
async def item_not_found_handler(request: Request, exc: ItemNotFound):
    return JSONResponse(status_code=404,
        content={"error": f"Item {exc.item_id} not found", "code": "NOT_FOUND"})

@app.get("/items/{id}")
def get_item(id: int):
    raise ItemNotFound(item_id=id)

# ✅ Override validation error response
@app.exception_handler(RequestValidationError)
async def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422,
        content={"errors": exc.errors()})
```

#### 2.4 **Validation**
- ✅ Data validation with Pydantic
- ✅ Custom validators
- ✅ Field constraints (min, max, regex)
- ✅ Conditional validation
- ✅ Pre and post validators
- ✅ Schema validation
- ✅ Error messages

```python
from validations import BaseModel, Field, field_validator, model_validator


# ✅ Field constraints
class SignUp(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=18, le=120)
    email: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")


# ✅ Custom field validator
class Product(BaseModel):
    name: str
    price: float

    @field_validator("price")
    @classmethod
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError("Price must be positive")
        return round(v, 2)


# ✅ Model-level validator (conditional)
class DateRange(BaseModel):
    start: str
    end: str

    @model_validator(mode="after")
    def end_after_start(self):
        if self.end < self.start:
            raise ValueError("End date must be after start date")
        return self
```

---

### Phase 3: Security & Authentication (2-3 weeks)

#### 3.1 **Security Basics**
- ✅ HTTPS/SSL
- ✅ CORS (Cross-Origin Resource Sharing)
- ✅ CSRF protection
- ✅ Security headers
- ✅ Rate limiting
- ✅ Input sanitization

```python
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Request

# ✅ CORS
app.add_middleware(CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://myapp.com"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

# ✅ Security headers middleware
@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response

# ✅ Rate limiting (pip install slowapi)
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

#### 3.2 **Authentication Methods**
- ✅ HTTP Basic Authentication
- ✅ Bearer Token Authentication
- ✅ API Key authentication
- ✅ Cookie-based authentication
- ✅ OAuth2 flows
- ✅ JWT (JSON Web Tokens)
- ✅ OpenID Connect

```python
from fastapi.security import (
    HTTPBasic, HTTPBasicCredentials,
    APIKeyHeader, OAuth2PasswordBearer, OAuth2PasswordRequestForm
)
from fastapi import Security, Depends
from jose import jwt, JWTError
from datetime import datetime, timedelta

# ✅ HTTP Basic Auth
security = HTTPBasic()
@app.get("/basic")
def basic(creds: HTTPBasicCredentials = Depends(security)):
    return {"user": creds.username}

# ✅ API Key
api_key_header = APIKeyHeader(name="X-API-Key")
async def verify_key(key: str = Security(api_key_header)):
    if key != "my-secret-key":
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return key

# ✅ JWT helpers
SECRET = "super-secret"; ALGO = "HS256"

def create_token(data: dict) -> str:
    payload = {**data, "exp": datetime.utcnow() + timedelta(minutes=30)}
    return jwt.encode(payload, SECRET, algorithm=ALGO)

def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET, algorithms=[ALGO])
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

# ✅ OAuth2 Password Flow
oauth2 = OAuth2PasswordBearer(tokenUrl="/token")

@app.post("/token")
def login(form: OAuth2PasswordRequestForm = Depends()):
    if form.username != "alice" or form.password != "pass":
        raise HTTPException(status_code=401, detail="Bad credentials")
    return {"access_token": create_token({"sub": form.username}), "token_type": "bearer"}

@app.get("/protected")
def protected(token: str = Depends(oauth2)):
    payload = decode_token(token)
    return {"user": payload["sub"]}
```

#### 3.3 **Authorization & Permissions**
- ✅ Role-based access control (RBAC)
- ✅ Permission-based access control
- ✅ Scope-based authorization
- ✅ Custom permission checks
- ✅ Authorization headers
- ✅ Token validation

```python
from enum import Enum

class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"

# ✅ RBAC dependency factory
def require_role(role: Role):
    def checker(token: str = Depends(oauth2)):
        payload = decode_token(token)
        if payload.get("role") != role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return payload
    return checker

@app.delete("/users/{id}", dependencies=[Depends(require_role(Role.ADMIN))])
def delete_user(id: int):
    return {"deleted": id}

# ✅ Scope-based authorization
@app.get("/reports", dependencies=[Depends(require_role(Role.ADMIN))])
def reports():
    return {"data": "sensitive report"}
```

#### 3.4 **Practical Security Implementation**
- ✅ User registration
- ✅ User login
- ✅ Password hashing (bcrypt, argon2)
- ✅ Token generation
- ✅ Token refresh
- ✅ Token revocation
- ✅ Account lockout
- ✅ 2FA/MFA

```python
from passlib.context import CryptContext

# ✅ Password hashing
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
def hash_pw(password: str) -> str: return pwd.hash(password)
def verify_pw(plain: str, hashed: str) -> bool: return pwd.verify(plain, hashed)

# ✅ Register + Login
db: dict = {}

class UserCreate(BaseModel):
    username: str
    password: str

@app.post("/register", status_code=201)
def register(user: UserCreate):
    if user.username in db:
        raise HTTPException(status_code=409, detail="Username taken")
    db[user.username] = hash_pw(user.password)
    return {"message": "Registered!"}

@app.post("/login")
def login_user(user: UserCreate):
    hashed = db.get(user.username)
    if not hashed or not verify_pw(user.password, hashed):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": create_token({"sub": user.username})}

# ✅ Token refresh
@app.post("/refresh")
def refresh(token: str = Depends(oauth2)):
    payload = decode_token(token)
    new_token = create_token({"sub": payload["sub"]})
    return {"access_token": new_token}
```

---

### Phase 4: Database Integration (2-3 weeks)

#### 4.1 **Database Fundamentals**
- ✅ SQL basics
- ✅ Database connections
- ✅ Connection pooling
- ✅ Transactions
- ✅ Database drivers

```python
# pip install sqlalchemy psycopg2-binary
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# ✅ SQLite (dev) / PostgreSQL (prod)
DATABASE_URL = "sqlite:///./app.db"
# DATABASE_URL = "postgresql://user:pass@localhost/mydb"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

# ✅ DB dependency with transaction support
def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()       # ✅ commit on success
    except Exception:
        db.rollback()     # ✅ rollback on error
        raise
    finally:
        db.close()
```

#### 4.2 **SQLAlchemy ORM**
- ✅ Installation and setup
- ✅ Engine and Sessions
- ✅ Base model creation
- ✅ Table definitions
- ✅ Column types and constraints
- ✅ Relationships (one-to-one, one-to-many, many-to-many)
- ✅ Foreign keys
- ✅ Query operations
- ✅ Filtering and ordering
- ✅ Joins
- ✅ Aggregations
- ✅ Pagination with ORM

```python
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship, Session
from datetime import datetime

# ✅ Model definitions
class User(Base):
    __tablename__ = "users"
    id         = Column(Integer, primary_key=True, index=True)
    name       = Column(String(100), nullable=False)
    email      = Column(String(200), unique=True, index=True)
    is_active  = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    posts      = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = "posts"
    id        = Column(Integer, primary_key=True)
    title     = Column(String(200))
    author_id = Column(Integer, ForeignKey("users.id"))
    author    = relationship("User", back_populates="posts")

# ✅ CRUD operations
def create_user(db: Session, name: str, email: str):
    user = User(name=name, email=email)
    db.add(user); db.commit(); db.refresh(user)
    return user

def get_user(db: Session, id: int):
    return db.query(User).filter(User.id == id).first()

def get_users(db: Session, skip=0, limit=10):
    return db.query(User).offset(skip).limit(limit).all()

def update_user(db: Session, id: int, name: str):
    user = get_user(db, id)
    user.name = name; db.commit(); db.refresh(user)
    return user

def delete_user(db: Session, id: int):
    user = get_user(db, id)
    db.delete(user); db.commit()

# ✅ Filtering, ordering, aggregation
def search_users(db: Session, keyword: str):
    return db.query(User).filter(User.name.ilike(f"%{keyword}%")).all()

def get_user_count(db: Session) -> int:
    return db.query(func.count(User.id)).scalar()

# ✅ Pagination
def paginate_users(db: Session, page=1, size=10):
    return db.query(User).offset((page-1)*size).limit(size).all()
```

#### 4.3 **Alembic Migrations**
- ✅ Installation
- ✅ Creating migrations
- ✅ Migration scripts
- ✅ Version control
- ✅ Upgrade and downgrade
- ✅ Auto migrations
- ✅ Custom migrations

```bash
# ✅ Setup
pip install alembic
alembic init alembic

# ✅ Create & apply
alembic revision --autogenerate -m "create users table"
alembic upgrade head

# ✅ Rollback
alembic downgrade -1
alembic downgrade base     # undo all

# ✅ Info
alembic current            # current version
alembic history            # all migrations
```

```python
# ✅ Migration file example
# alembic/versions/abc123_create_users.py
def upgrade():
    op.create_table("users",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("email", sa.String(200), unique=True, nullable=False),
        sa.Column("name", sa.String(100), nullable=False),
    )

def downgrade():
    op.drop_table("users")
```

#### 4.4 **Alternative ORMs**
- ✅ Tortoise ORM (async)
- ✅ Databases library
- ✅ Peewee
- ✅ Raw SQL with async support

```python
# ✅ Tortoise ORM (async-native)
# pip install tortoise-orm
from tortoise import fields
from tortoise.models import Model

class User(Model):
    id    = fields.IntField(pk=True)
    name  = fields.CharField(max_length=100)
    email = fields.CharField(max_length=200, unique=True)

    class Meta:
        table = "users"

# Async usage
async def create(name: str, email: str):
    return await User.create(name=name, email=email)

async def get_all():
    return await User.all().values()
```

#### 4.5 **Database Best Practices**
- ✅ Connection string management
- ✅ Environment variables
- ✅ Database pooling
- ✅ Query optimization
- ✅ Indexing strategies

```python
# ✅ .env file
# DATABASE_URL=postgresql://user:pass@localhost/mydb

# ✅ config.py with pydantic-settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    pool_size: int = 5
    max_overflow: int = 10

    class Config:
        env_file = ".env"

settings = Settings()

# ✅ Engine with pool settings
engine = create_engine(
    settings.database_url,
    pool_size=settings.pool_size,
    max_overflow=settings.max_overflow,
    pool_pre_ping=True,   # test connections before use
)
```

---

### Phase 5: Advanced Topics (3-4 weeks)

#### 5.1 **WebSockets**
- ✅ WebSocket basics
- ✅ Establishing connections
- ✅ Sending/receiving messages
- ✅ Connection management
- ✅ Broadcasting
- ✅ Room/Channel management
- ✅ Error handling
- ✅ Reconnection strategies

```python
from fastapi import WebSocket, WebSocketDisconnect
from typing import List

# ✅ Basic WebSocket
@app.websocket("/ws")
async def ws_basic(websocket: WebSocket):
    await websocket.accept()
    while True:
        data = await websocket.receive_text()
        await websocket.send_text(f"Echo: {data}")

# ✅ Connection manager (broadcasting / rooms)
class Manager:
    def __init__(self):
        self.connections: List[WebSocket] = []

    async def connect(self, ws: WebSocket):
        await ws.accept()
        self.connections.append(ws)

    def disconnect(self, ws: WebSocket):
        self.connections.remove(ws)

    async def broadcast(self, msg: str):
        for conn in self.connections:
            await conn.send_text(msg)

manager = Manager()

@app.websocket("/chat/{user}")
async def chat(websocket: WebSocket, user: str):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"{user}: {data}")
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"{user} left")
```

#### 5.2 **Background Tasks**
- ✅ BackgroundTasks class
- ✅ Celery integration
- ✅ RQ (Redis Queue)
- ✅ APScheduler
- ✅ Task scheduling
- ✅ Task queuing
- ✅ Task monitoring
- ✅ Retry mechanisms

```python
from fastapi import BackgroundTasks
import time

# ✅ Built-in BackgroundTasks
def send_email(email: str, msg: str):
    time.sleep(2)
    print(f"Email sent to {email}: {msg}")

@app.post("/notify")
def notify(email: str, bg: BackgroundTasks):
    bg.add_task(send_email, email, "Welcome!")
    return {"status": "queued"}

# ✅ Celery (pip install celery redis)
from celery import Celery
celery = Celery("tasks", broker="redis://localhost:6379/0")

@celery.task(bind=True, max_retries=3)
def process_image(self, path: str):
    try:
        print(f"Processing {path}")
    except Exception as exc:
        raise self.retry(exc=exc, countdown=5)  # ✅ retry with delay

@app.post("/process")
def trigger(path: str):
    task = process_image.delay(path)
    return {"task_id": task.id}
```

#### 5.3 **Caching**
- ✅ In-memory caching
- ✅ Redis integration
- ✅ Cache headers
- ✅ Cache invalidation
- ✅ Distributed caching
- ✅ Cache key strategies

```python
# pip install redis
import redis, json

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

# ✅ In-memory simple cache
_cache: dict = {}

@app.get("/items/{id}")
def get_item_cached(id: int):
    if id in _cache:
        return _cache[id]   # ✅ cache hit
    item = {"id": id, "name": "Widget"}
    _cache[id] = item
    return item

# ✅ Redis cache with TTL
@app.get("/users/{id}")
def get_user_redis(id: int, db=Depends(get_db)):
    key = f"user:{id}"
    cached = r.get(key)
    if cached:
        return json.loads(cached)           # ✅ hit
    user = get_user(db, id)
    r.setex(key, 60, json.dumps({"id": user.id, "name": user.name}))  # TTL=60s
    return user

# ✅ Cache invalidation
@app.put("/users/{id}")
def update_user_cached(id: int, name: str, db=Depends(get_db)):
    user = update_user(db, id, name)
    r.delete(f"user:{id}")   # ✅ invalidate cache on update
    return user
```

#### 5.4 **Streaming & Real-time**
- ✅ Server-Sent Events (SSE)
- ✅ Streaming responses
- ✅ File streaming
- ✅ Long polling
- ✅ Real-time updates
- ✅ Chunked encoding

```python
from fastapi.responses import StreamingResponse
import asyncio

# ✅ SSE (Server-Sent Events)
async def event_stream():
    for i in range(10):
        yield f"data: Update #{i}\n\n"
        await asyncio.sleep(1)
    yield "data: stream complete\n\n"

@app.get("/events")
async def sse():
    return StreamingResponse(event_stream(), media_type="text/event-stream")

# ✅ Large file streaming
@app.get("/stream-file")
async def stream_file():
    async def read_chunks():
        with open("large_file.bin", "rb") as f:
            while chunk := f.read(1024 * 64):  # 64KB chunks
                yield chunk
    return StreamingResponse(read_chunks(), media_type="application/octet-stream")
```

#### 5.5 **Middleware**
- ✅ Creating custom middleware
- ✅ Middleware order
- ✅ Request/response processing
- ✅ Error handling middleware
- ✅ Logging middleware
- ✅ CORS middleware
- ✅ Authentication middleware

```python
import time
from fastapi import Request
from fastapi.responses import JSONResponse

# ✅ Logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    elapsed = time.time() - start
    print(f"{request.method} {request.url} → {response.status_code} ({elapsed:.3f}s)")
    return response

# ✅ Auth middleware (skip public paths)
PUBLIC = ["/docs", "/openapi.json", "/token", "/register"]

@app.middleware("http")
async def auth_middleware(request: Request, call_next):
    if request.url.path in PUBLIC:
        return await call_next(request)
    token = request.headers.get("Authorization", "")
    if not token.startswith("Bearer "):
        return JSONResponse(status_code=401, content={"detail": "Unauthorized"})
    return await call_next(request)
```

#### 5.6 **Monitoring & Logging**
- ✅ Structured logging
- ✅ Application monitoring
- ✅ Performance monitoring
- ✅ Error tracking
- ✅ APM integration
- ✅ Health checks
- ✅ Metrics collection
- ✅ Log aggregation

```python
import logging, sys
from datetime import datetime

# ✅ Structured logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

@app.get("/items/{id}")
def get_item(id: int):
    logger.info(f"Fetching item id={id}")
    if id <= 0:
        logger.warning(f"Invalid id={id}")
        raise HTTPException(status_code=400, detail="Invalid ID")
    logger.debug(f"Item {id} found")
    return {"id": id}

# ✅ Health check endpoint
@app.get("/health", tags=["Monitoring"])
def health():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat(), "version": "1.0.0"}

# ✅ Metrics endpoint (basic)
request_count = 0

@app.middleware("http")
async def count_requests(request: Request, call_next):
    global request_count
    request_count += 1
    return await call_next(request)

@app.get("/metrics", tags=["Monitoring"])
def metrics():
    return {"total_requests": request_count}
```

---

### Phase 6: Testing (2 weeks)

#### 6.1 **Testing Frameworks**
- ✅ pytest
- ✅ pytest-asyncio
- ✅ TestClient
- ✅ Fixtures
- ✅ Mocking

```python
# pip install pytest pytest-asyncio httpx
from fastapi.testclient import TestClient
from main import app
import pytest

client = TestClient(app)

# ✅ Basic pytest test
def test_root():
    res = client.get("/")
    assert res.status_code == 200
    assert res.json() == {"message": "Hello FastAPI!"}

# ✅ pytest-asyncio for async tests
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_async():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        res = await ac.get("/")
        assert res.status_code == 200

# ✅ Fixtures
@pytest.fixture
def auth_headers():
    res = client.post("/token", data={"username": "alice", "password": "pass"})
    token = res.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
```

#### 6.2 **Testing Types**
- ✅ Unit tests
- ✅ Integration tests
- ✅ End-to-end tests
- ✅ API tests
- ✅ Database tests
- ✅ WebSocket tests

```python
# ✅ Unit test (pure function)
from app.utils import calculate_discount

def test_discount():
    assert calculate_discount(100, 10) == 90.0

# ✅ Integration test (full flow)
def test_register_and_login():
    client.post("/register", json={"username": "bob", "password": "pass1234"})
    res = client.post("/login", json={"username": "bob", "password": "pass1234"})
    assert res.status_code == 200
    assert "access_token" in res.json()

# ✅ Database test (in-memory SQLite)
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    session = Session()
    yield session
    session.close()

# ✅ WebSocket test
def test_websocket():
    with client.websocket_connect("/ws") as ws:
        ws.send_text("hello")
        data = ws.receive_text()
        assert data == "Echo: hello"
```

#### 6.3 **Test Coverage**
- ✅ Coverage measurement
- ✅ Coverage reports
- ✅ Coverage tools
- ✅ Minimum coverage thresholds

```bash
# pip install pytest-cov
pytest --cov=app --cov-report=html          # HTML report
pytest --cov=app --cov-report=term-missing  # Terminal report
pytest --cov=app --cov-fail-under=80        # Fail if < 80% coverage
```

#### 6.4 **Testing Best Practices**
- ✅ Test organization
- ✅ Test naming
- ✅ Test isolation
- ✅ Test fixtures
- ✅ Mock and patch
- ✅ Async test handling

```python
# ✅ Test naming convention
def test_create_user_returns_201(): ...
def test_login_with_wrong_password_returns_401(): ...
def test_delete_user_as_admin_returns_204(): ...

# ✅ Mock external service
from unittest.mock import patch, MagicMock

def test_send_email_called():
    with patch("app.services.email.send_email") as mock_email:
        client.post("/notify", json={"email": "test@test.com"})
        mock_email.assert_called_once()

# ✅ Dependency override for testing
def override_get_db():
    yield test_db_session

app.dependency_overrides[get_db] = override_get_db
```

---

### Phase 7: Deployment & DevOps (2-3 weeks)

#### 7.1 **Deployment Basics**
- ✅ ASGI servers (Uvicorn, Hypercorn, Daphne)
- ✅ Server configuration
- ✅ Process managers (gunicorn with uvicorn workers, supervisor)
- ✅ Reverse proxies (Nginx, Apache)
- ✅ Load balancing
- ✅ SSL/TLS certificates

```bash
# ✅ Dev server
uvicorn main:app --reload --port 8001

# ✅ Production with Gunicorn + Uvicorn workers
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8001

# ✅ Nginx config (reverse proxy)
# /etc/nginx/sites-available/fastapi
# server {
#     listen 80;
#     server_name myapp.com;
#     location / {
#         proxy_pass http://127.0.0.1:8001;
#         proxy_set_header Host $host;
#         proxy_set_header X-Real-IP $remote_addr;
#     }
# }
```

#### 7.2 **Containerization**
- ✅ Docker basics
- ✅ Dockerfile creation
- ✅ Image optimization
- ✅ Docker Compose
- ✅ Container orchestration
- ✅ Environment variables in containers

```dockerfile
# ✅ Dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8001
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
```

```yaml
# ✅ docker-compose.yml
version: "3.9"
services:
  api:
    build: .
    ports: ["8001:8001"]
    environment:
      - DATABASE_URL=postgresql://postgres:postgres@db/mydb
    depends_on: [db]
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: postgres
      POSTGRES_DB: mydb
    volumes: [pgdata:/var/lib/postgresql/data]
volumes:
  pgdata:
```

#### 7.3 **Cloud Deployment**
- ✅ AWS (EC2, ECS, Lambda, App Runner)
- ✅ Google Cloud (Cloud Run, App Engine)
- ✅ Azure (App Service, Container Instances)
- ✅ Heroku
- ✅ DigitalOcean
- ✅ PaaS platforms

```bash
# ✅ Deploy to AWS App Runner (simplest AWS option)
# 1. Push Docker image to ECR
aws ecr create-repository --repository-name fastapi-app
docker tag fastapi-app:latest <account>.dkr.ecr.<region>.amazonaws.com/fastapi-app
docker push <account>.dkr.ecr.<region>.amazonaws.com/fastapi-app

# 2. Create App Runner service from ECR image in AWS Console

# ✅ Google Cloud Run
gcloud run deploy fastapi-app \
  --image gcr.io/PROJECT/fastapi-app \
  --platform managed --region us-central1 --allow-unauthenticated
```

#### 7.4 **CI/CD**
- ✅ GitHub Actions
- ✅ GitLab CI
- ✅ Jenkins
- ✅ CircleCI
- ✅ Automated testing
- ✅ Automated deployment
- ✅ Release pipelines

```yaml
# ✅ .github/workflows/deploy.yml
name: Test & Deploy
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with: { python-version: "3.14" }
      - run: pip install -r requirements.txt
      - run: pytest --cov=app
  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - run: echo "Deploy to production here"
```

#### 7.5 **Production Considerations**
- ✅ Environment configuration
- ✅ Secret management
- ✅ Database backups
- ✅ Monitoring and alerts
- ✅ Error tracking
- ✅ Log management
- ✅ Health checks
- ✅ Graceful shutdown

```python
# ✅ Graceful shutdown with lifespan
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 App starting — connect DB, warm cache...")
    yield
    print("🛑 App shutting down — close connections...")

app = FastAPI(lifespan=lifespan)

# ✅ Secret management via environment variables
import os
SECRET_KEY = os.getenv("SECRET_KEY")  # never hardcode!
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY environment variable not set!")
```

---

### Phase 8: Advanced Patterns & Optimization (3-4 weeks)

#### 8.1 **Architectural Patterns**
- ✅ Repository pattern
- ✅ Service layer pattern
- ✅ Dependency injection patterns
- ✅ Factory pattern
- ✅ Singleton pattern
- ✅ Observer pattern
- ✅ Strategy pattern

```python
# ✅ Repository pattern
class UserRepository:
    def __init__(self, db: Session):
        self.db = db
    def get(self, id: int): return self.db.query(User).filter(User.id == id).first()
    def create(self, name: str, email: str):
        user = User(name=name, email=email)
        self.db.add(user); self.db.commit(); self.db.refresh(user)
        return user
    def delete(self, id: int):
        user = self.get(id)
        if user: self.db.delete(user); self.db.commit()

# ✅ Service layer (business logic)
class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo
    def register(self, name: str, email: str, password: str):
        return self.repo.create(name, email)
    def get_or_404(self, id: int):
        user = self.repo.get(id)
        if not user: raise HTTPException(status_code=404, detail="Not found")
        return user

# ✅ DI wiring
def get_user_service(db: Session = Depends(get_db)) -> UserService:
    return UserService(UserRepository(db))

@app.get("/users/{id}")
def get_user(id: int, svc: UserService = Depends(get_user_service)):
    return svc.get_or_404(id)
```

#### 8.2 **API Design Patterns**
- ✅ REST API best practices
- ✅ Versioning strategies
- ✅ Pagination patterns
- ✅ Filtering strategies
- ✅ Sorting strategies
- ✅ Search implementation
- ✅ Bulk operations
- ✅ Partial updates (PATCH)
- ✅ Soft deletes

```python
from validations import BaseModel
from typing import Generic, TypeVar, List, Optional
from datetime import datetime

T = TypeVar("T")


# ✅ Generic pagination response
class Page(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    size: int
    pages: int


@app.get("/users", response_model=Page[UserOut])
def list_users(page: int = 1, size: int = 10, db=Depends(get_db)):
    total = db.query(User).count()
    users = db.query(User).offset((page - 1) * size).limit(size).all()
    return Page(items=users, total=total, page=page, size=size, pages=-(-total // size))


# ✅ PATCH (partial update — only update provided fields)
class UserPatch(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None


@app.patch("/users/{id}")
def patch_user(id: int, data: UserPatch, db=Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    for field, val in data.model_dump(exclude_unset=True).items():
        setattr(user, field, val)
    db.commit();
    db.refresh(user)
    return user


# ✅ Soft delete
class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    deleted_at = Column(DateTime, nullable=True)


@app.delete("/items/{id}")
def soft_delete(id: int, db=Depends(get_db)):
    item = db.query(Item).filter(Item.id == id).first()
    item.deleted_at = datetime.utcnow()
    db.commit()
    return {"deleted": id}


# ✅ API versioning
v1 = APIRouter(prefix="/api/v1", tags=["v1"])
v2 = APIRouter(prefix="/api/v2", tags=["v2"])


@v1.get("/users")
def users_v1(): return {"version": "v1", "users": []}


@v2.get("/users")
def users_v2(): return {"version": "v2", "users": [], "meta": {"total": 0}}
```

#### 8.3 **Performance Optimization**
- ✅ Query optimization
- ✅ N+1 query prevention
- ✅ Indexing strategies
- ✅ Caching strategies
- ✅ Async optimization
- ✅ Connection pooling
- ✅ Response compression
- ✅ Lazy loading

```python
from sqlalchemy.orm import joinedload
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import select

# ✅ N+1 prevention with joinedload
def get_users_with_posts(db: Session):
    return db.query(User).options(joinedload(User.posts)).all()  # 1 JOIN query

# ✅ Async DB (fastest option)
async_engine = create_async_engine("postgresql+asyncpg://user:pass@localhost/mydb")

async def get_async_db():
    async with AsyncSession(async_engine) as session:
        yield session

@app.get("/users/{id}")
async def get_user_async(id: int, db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(User).where(User.id == id))
    return result.scalar_one_or_none()

# ✅ Response compression (pip install brotli)
from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=1000)
```

#### 8.4 **Scalability**
- ✅ Horizontal scaling
- ✅ Database sharding
- ✅ API rate limiting
- ✅ Circuit breakers
- ✅ Service discovery
- ✅ Load balancing strategies
- ✅ Caching layers
- ✅ Queue systems

```python
# ✅ Circuit breaker pattern (pip install pybreaker)
import pybreaker

db_breaker = pybreaker.CircuitBreaker(fail_max=5, reset_timeout=60)

@db_breaker
def call_external_service(url: str):
    import httpx
    return httpx.get(url, timeout=5)

@app.get("/external-data")
def external_data():
    try:
        return call_external_service("https://api.example.com/data")
    except pybreaker.CircuitBreakerError:
        raise HTTPException(status_code=503, detail="Service temporarily unavailable")
```

#### 8.5 **Microservices**
- ✅ Service decomposition
- ✅ Inter-service communication
- ✅ Event-driven architecture
- ✅ API Gateway pattern
- ✅ Service mesh (Istio)
- ✅ Distributed tracing
- ✅ Saga pattern
- ✅ CQRS

```python
# ✅ Inter-service HTTP call with httpx
import httpx

@app.get("/user-orders/{user_id}")
async def user_orders(user_id: int):
    async with httpx.AsyncClient() as client:
        user_res = await client.get(f"http://user-service/users/{user_id}")
        orders_res = await client.get(f"http://order-service/orders?user_id={user_id}")
    return {"user": user_res.json(), "orders": orders_res.json()}

# ✅ Event publishing (pip install aiokafka)
from aiokafka import AIOKafkaProducer
import json

async def publish_event(topic: str, data: dict):
    producer = AIOKafkaProducer(bootstrap_servers="localhost:9092")
    await producer.start()
    await producer.send_and_wait(topic, json.dumps(data).encode())
    await producer.stop()

@app.post("/orders")
async def create_order(order: dict):
    # create order in DB...
    await publish_event("order.created", {"order_id": 1, "status": "created"})
    return {"order_id": 1}
```

---

### Phase 9: Integration & Third-Party Services (2-3 weeks)

#### 9.1 **Common Integrations**
- ✅ Email services (SendGrid, AWS SES)
- ✅ SMS services (Twilio)
- ✅ Payment processing (Stripe, PayPal)
- ✅ Cloud storage (AWS S3, Google Cloud Storage, Azure Blob)
- ✅ Search engines (Elasticsearch, Algolia)
- ✅ Analytics (Mixpanel, Amplitude)
- ✅ Message queues (RabbitMQ, Kafka)
- ✅ External APIs

```python
# ✅ SendGrid email
# pip install sendgrid
import sendgrid
from sendgrid.helpers.mail import Mail

def send_email(to: str, subject: str, body: str):
    sg = sendgrid.SendGridAPIClient(api_key="SG.xxx")
    sg.send(Mail(from_email="noreply@app.com", to_emails=to, subject=subject, plain_text_content=body))

# ✅ Twilio SMS
# pip install twilio
from twilio.rest import Client

def send_sms(to: str, message: str):
    client = Client("ACCOUNT_SID", "AUTH_TOKEN")
    client.messages.create(body=message, from_="+1234567890", to=to)

# ✅ Stripe payment
# pip install stripe
import stripe
stripe.api_key = "sk_test_..."

@app.post("/checkout")
def checkout(amount: int):
    intent = stripe.PaymentIntent.create(amount=amount*100, currency="usd")
    return {"client_secret": intent.client_secret}

# ✅ AWS S3 upload
# pip install boto3
import boto3
from fastapi import UploadFile

s3 = boto3.client("s3")

@app.post("/upload-s3")
async def upload_s3(file: UploadFile = File(...)):
    s3.upload_fileobj(file.file, "my-bucket", f"uploads/{file.filename}")
    return {"url": f"https://my-bucket.s3.amazonaws.com/uploads/{file.filename}"}
```

#### 9.2 **Social Authentication**
- ✅ Google OAuth
- ✅ GitHub OAuth
- ✅ Facebook OAuth
- ✅ Twitter/X OAuth
- ✅ LinkedIn OAuth

```python
# ✅ Google OAuth2 (pip install authlib)
from authlib.integrations.starlette_client import OAuth
from starlette.requests import Request

oauth = OAuth()
oauth.register("google",
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile"})

@app.get("/auth/google")
async def google_login(request: Request):
    return await oauth.google.authorize_redirect(request, "http://localhost:8001/auth/callback")

@app.get("/auth/callback")
async def google_callback(request: Request):
    token = await oauth.google.authorize_access_token(request)
    user = token.get("userinfo")
    return {"email": user["email"], "name": user["name"]}
```

#### 9.3 **Document Processing**
- ✅ PDF generation
- ✅ Excel exports
- ✅ CSV handling
- ✅ Image processing
- ✅ Video processing

```python
# ✅ CSV export
import csv, io
from fastapi.responses import StreamingResponse

@app.get("/export/csv")
def export_csv(db=Depends(get_db)):
    users = get_users(db)
    def generate():
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["id", "name", "email"])
        for u in users:
            writer.writerow([u.id, u.name, u.email])
        output.seek(0)
        yield output.read()
    return StreamingResponse(generate(), media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=users.csv"})

# ✅ PDF (pip install reportlab)
from reportlab.pdfgen import canvas as pdfcanvas

@app.get("/export/pdf")
def export_pdf():
    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf)
    c.drawString(100, 750, "FastAPI Report")
    c.save()
    buf.seek(0)
    return StreamingResponse(buf, media_type="application/pdf",
        headers={"Content-Disposition": "attachment; filename=report.pdf"})
```

#### 9.4 **Notifications**
- ✅ Email notifications
- ✅ SMS notifications
- ✅ Push notifications
- ✅ In-app notifications
- ✅ Webhook notifications

```python
# ✅ Webhook notification
import httpx

async def send_webhook(url: str, payload: dict):
    async with httpx.AsyncClient() as client:
        await client.post(url, json=payload, timeout=10)

@app.post("/orders")
async def place_order(order: dict, bg: BackgroundTasks):
    # save order...
    bg.add_task(send_webhook, "https://partner.com/webhook",
        {"event": "order.created", "data": order})
    return {"message": "Order placed"}
```

---

### Phase 10: Advanced Security Topics (2-3 weeks)

#### 10.1 **Security Best Practices**
- ✅ Secure coding practices
- ✅ OWASP Top 10
- ✅ SQL injection prevention
- ✅ XSS prevention
- ✅ CSRF prevention
- ✅ Rate limiting strategies
- ✅ DDoS protection
- ✅ Security headers
- ✅ API key rotation
- ✅ Audit logging

```python
from sqlalchemy import text
from datetime import datetime

# ✅ SQL injection prevention — NEVER use string formatting
# ❌ WRONG:  f"SELECT * FROM users WHERE name = '{name}'"
# ✅ CORRECT: Use ORM or parameterized queries
def find_user(db, name: str):
    return db.query(User).filter(User.name == name).first()  # ✅ ORM
    # OR: db.execute(text("SELECT * FROM users WHERE name = :n"), {"n": name})

# ✅ Audit logging
audit_log = []

def log_action(user_id: int, action: str, resource: str):
    audit_log.append({
        "user_id": user_id,
        "action": action,
        "resource": resource,
        "timestamp": datetime.utcnow().isoformat()
    })

@app.delete("/users/{id}")
def delete_user(id: int, current_user=Depends(get_current_user_api)):
    log_action(current_user["id"], "DELETE", f"user:{id}")
    return {"deleted": id}

# ✅ API key rotation — return new key, invalidate old
@app.post("/rotate-key")
def rotate_api_key(current_user=Depends(get_current_user_api)):
    import secrets
    new_key = secrets.token_urlsafe(32)
    # save new_key to DB, invalidate old...
    return {"api_key": new_key}
```

#### 10.2 **Data Protection**
- ✅ Encryption at rest
- ✅ Encryption in transit
- ✅ Data masking
- ✅ PII protection
- ✅ GDPR compliance
- ✅ Data retention policies
- ✅ Secure deletion

```python
# pip install cryptography
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

# ✅ Encrypt sensitive data before storing
def encrypt(data: str) -> str: return cipher.encrypt(data.encode()).decode()
def decrypt(token: str) -> str: return cipher.decrypt(token.encode()).decode()

encrypted_ssn = encrypt("123-45-6789")
original = decrypt(encrypted_ssn)

# ✅ Data masking in response
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    @property
    def masked_email(self):
        parts = self.email.split("@")
        return f"{parts[0][:2]}***@{parts[1]}"

# ✅ GDPR — right to erasure
@app.delete("/users/{id}/gdpr-erase")
def gdpr_erase(id: int, db=Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    user.name = "DELETED"
    user.email = f"deleted_{id}@deleted.com"  # anonymize instead of delete
    db.commit()
    return {"message": "User data erased (GDPR)"}
```

#### 10.3 **Vulnerability Management**
- ✅ Dependency scanning
- ✅ Static code analysis
- ✅ Dynamic analysis
- ✅ Penetration testing
- ✅ Security scanning
- ✅ Vulnerability disclosure
- ✅ CVE management

```bash
# ✅ Scan dependencies for CVEs
pip install pip-audit
pip-audit                        # checks all installed packages

# ✅ Static analysis with bandit
pip install bandit
bandit -r app/                   # scan app folder for security issues

# ✅ Lint/format with ruff (already in your Django project!)
ruff check app/
ruff format app/

# ✅ Check outdated packages
pip list --outdated
```

---

### Phase 11: Documentation & Communication (1-2 weeks)

#### 11.1 **API Documentation**
- ✅ OpenAPI/Swagger
- ✅ ReDoc
- ✅ Custom documentation
- ✅ Endpoint documentation
- ✅ Example requests/responses
- ✅ Error documentation
- ✅ Rate limit documentation

```python
# ✅ Custom OpenAPI metadata
app = FastAPI(
    title="My FastAPI App",
    description="Production-ready REST API built with FastAPI",
    version="1.0.0",
    contact={"name": "Support", "email": "support@myapp.com"},
    license_info={"name": "MIT"},
    docs_url="/docs",     # Swagger UI
    redoc_url="/redoc",   # ReDoc
)

# ✅ Endpoint documentation with examples
@app.post(
    "/users",
    status_code=201,
    summary="Create a new user",
    description="Creates a new user account. Email must be unique.",
    response_description="The newly created user",
    tags=["Users"],
    responses={
        409: {"description": "Email already exists"},
        422: {"description": "Validation error"},
    }
)
def create_user(user: UserCreate):
    """
    Create a new user:
    - **username**: 3-20 chars, alphanumeric
    - **email**: valid email address
    - **password**: minimum 8 characters
    """
    return {"id": 1, "username": user.username}

# ✅ Response example in schema
class UserOut(BaseModel):
    id: int
    name: str
    email: str
    model_config = {
        "json_schema_extra": {
            "examples": [{"id": 1, "name": "Alice", "email": "alice@example.com"}]
        }
    }
```

#### 11.2 **Code Documentation**
- ✅ Docstrings
- ✅ Type hints documentation
- ✅ README files
- ✅ Architecture documentation
- ✅ Setup guides
- ✅ Troubleshooting guides

```python
# ✅ Proper docstrings
def calculate_discount(price: float, percent: float) -> float:
    """
    Calculate the discounted price.

    Args:
        price: Original price in USD.
        percent: Discount percentage (0-100).

    Returns:
        Discounted price.

    Raises:
        ValueError: If percent is not between 0 and 100.

    Example:
        >>> calculate_discount(100.0, 10.0)
        90.0
    """
    if not 0 <= percent <= 100:
        raise ValueError("Percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)
```

#### 11.3 **Communication & Versioning**
- ✅ Semantic versioning
- ✅ Changelog management
- ✅ API versioning
- ✅ Deprecation strategies
- ✅ Release notes
- ✅ Breaking changes communication

```python
# ✅ Deprecation warning in response header
from fastapi import Response

@app.get("/api/v1/users")
def list_users_v1(response: Response):
    response.headers["Deprecation"] = "true"
    response.headers["Sunset"] = "Sat, 31 Dec 2026 23:59:59 GMT"
    response.headers["Link"] = '</api/v2/users>; rel="successor-version"'
    return {"warning": "v1 deprecated, use /api/v2/users", "users": []}

# ✅ Version header routing
@app.get("/users")
def get_users(api_version: str = Header(default="v1")):
    if api_version == "v2":
        return {"users": [], "meta": {"total": 0}}
    return {"users": []}
```

---

### Phase 12: Real-World Projects & Specializations (Ongoing)

#### 12.1 **Project Types**
- ✅ CRUD APIs
- ✅ Real-time applications (WebSocket)
- ✅ Microservices
- ✅ GraphQL APIs
- ✅ Event-driven systems
- ✅ Batch processing systems
- ✅ Data pipelines
- ✅ Content management systems

```python
# ✅ Complete CRUD API example
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from validations import BaseModel
from typing import Optional, List


class PostCreate(BaseModel):
    title: str
    content: str


class PostPatch(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None


class PostOut(BaseModel):
    id: int;
    title: str;
    content: str
    model_config = {"from_attributes": True}


@app.get("/posts", response_model=List[PostOut])
def list_posts(db=Depends(get_db)):
    return db.query(Post).all()


@app.post("/posts", response_model=PostOut, status_code=201)
def create_post(p: PostCreate, db=Depends(get_db)):
    post = Post(**p.model_dump())
    db.add(post);
    db.commit();
    db.refresh(post)
    return post


@app.get("/posts/{id}", response_model=PostOut)
def get_post(id: int, db=Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post: raise HTTPException(404, "Not found")
    return post


@app.patch("/posts/{id}", response_model=PostOut)
def patch_post(id: int, data: PostPatch, db=Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(post, k, v)
    db.commit();
    db.refresh(post);
    return post


@app.delete("/posts/{id}", status_code=204)
def delete_post(id: int, db=Depends(get_db)):
    post = db.query(Post).filter(Post.id == id).first()
    if not post: raise HTTPException(404, "Not found")
    db.delete(post);
    db.commit()
```

#### 12.2 **Domain-Specific Topics**
- ✅ E-commerce APIs
- ✅ Social media APIs
- ✅ IoT backend systems
- ✅ Financial APIs
- ✅ Healthcare APIs (HIPAA)
- ✅ SaaS platforms
- ✅ Mobile app backends

```python
# ✅ E-commerce — cart endpoint
@app.post("/cart/{user_id}/add")
def add_to_cart(user_id: int, product_id: int, qty: int = 1, db=Depends(get_db)):
    cart_item = CartItem(user_id=user_id, product_id=product_id, quantity=qty)
    db.add(cart_item); db.commit()
    return {"message": f"Added {qty} x product {product_id} to cart"}

# ✅ IoT — sensor data ingestion
class SensorReading(BaseModel):
    device_id: str
    temperature: float
    humidity: float
    timestamp: str

@app.post("/iot/reading")
async def ingest_reading(reading: SensorReading, bg: BackgroundTasks):
    bg.add_task(process_reading, reading)
    return {"status": "received"}
```

#### 12.3 **Advanced Frameworks & Tools**
- ✅ Starlette (underlying FastAPI framework)
- ✅ Strawberry (GraphQL)
- ✅ API Star (API design)
- ✅ Ariadne (GraphQL)
- ✅ Encoder (JSON encoding)
- ✅ Python-Jose (JWT)
- ✅ Passlib (password hashing)

```python
# ✅ Strawberry GraphQL (pip install strawberry-graphql[fastapi])
import strawberry
from strawberry.fastapi import GraphQLRouter

@strawberry.type
class UserGQL:
    id: int
    name: str
    email: str

@strawberry.type
class Query:
    @strawberry.field
    def user(self, id: int) -> UserGQL:
        return UserGQL(id=id, name="Alice", email="alice@example.com")

    @strawberry.field
    def users(self) -> list[UserGQL]:
        return [UserGQL(id=1, name="Alice", email="alice@example.com")]

schema = strawberry.Schema(query=Query)
app.include_router(GraphQLRouter(schema), prefix="/graphql")
# Visit: http://localhost:8001/graphql  ← GraphQL playground

# ✅ Python-Jose JWT
from jose import jwt
token = jwt.encode({"sub": "alice", "role": "admin"}, "secret", algorithm="HS256")
payload = jwt.decode(token, "secret", algorithms=["HS256"])

# ✅ Passlib password hashing
from passlib.context import CryptContext
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
hashed = pwd.hash("mypassword")
is_valid = pwd.verify("mypassword", hashed)  # True
```

---

## 🎯 FastAPI Interview & Job Readiness Guide

> ⚠️ **This section covers what companies ACTUALLY ask in FastAPI interviews and what you MUST know to work in a real team.** The Learning Path above lists topics — this section gives you the real working code for the ones most commonly tested.

---

### 1. 🔁 Alembic Migrations — Managing Database Schema Changes

**WHY companies care:** In production, you can NEVER drop and recreate tables. You need migrations to safely change your database schema without losing data. Every single company using FastAPI + SQLAlchemy will ask: *"How do you manage schema changes?"*

**Step 1: Install Alembic**
```bash
pip install alembic
```

**Step 2: Initialise Alembic in your project**
```bash
alembic init alembic
# This creates:
# alembic/
#   env.py          ← Configure your DB URL here
#   versions/       ← Migration files go here
# alembic.ini       ← Main config file
```

**Step 3: Edit `alembic/env.py` to point to your models**
```python
# alembic/env.py  — find these lines and update them
from database.connection import Base          # ← Import your Base
from database import db_models                # ← Import models so Alembic sees them
from config import get_settings

settings = get_settings()
config.set_main_option("sqlalchemy.url", settings.database_url)  # ← Use your URL

target_metadata = Base.metadata               # ← Tell Alembic about your tables
```

**Step 4: Create your first migration**
```bash
alembic revision --autogenerate -m "create users table"
# Alembic compares your models to the DB and generates a migration file
```

**Step 5: Apply the migration**
```bash
alembic upgrade head      # Apply ALL pending migrations
alembic upgrade +1        # Apply only the NEXT migration
```

**Step 6: Other useful commands**
```bash
alembic downgrade -1          # Undo the last migration
alembic downgrade base        # Undo ALL migrations (back to empty DB)
alembic current               # Show which migration is currently applied
alembic history               # Show all migrations in order
alembic show <revision_id>    # Show what a specific migration does
```

**What a generated migration file looks like:**
```python
# alembic/versions/abc123_create_users_table.py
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

**Adding a column to existing table:**
```bash
# 1. Update your SQLAlchemy model in db_models.py
# 2. Generate migration
alembic revision --autogenerate -m "add phone column to users"
# 3. Apply
alembic upgrade head
```

> 🔑 **Interview Answer:** *"We use Alembic for schema migrations. Each change is a versioned file with `upgrade()` and `downgrade()`. We apply with `alembic upgrade head` in our CI/CD pipeline before starting the app."*

---

### 2. 🔐 OAuth2PasswordBearer — The Standard FastAPI Auth Pattern

**WHY companies care:** FastAPI has a built-in `OAuth2PasswordBearer` which is the STANDARD pattern for JWT auth in FastAPI. Using raw `HTTPBearer` works but interviewers will ask: *"Do you know the FastAPI-native OAuth2 pattern?"*

```python
# security/auth.py — Complete production-ready auth setup
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from database.connection import get_db
from database.db_models import User
from config import get_settings

settings = get_settings()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# This tells FastAPI: "To get a token, POST to /auth/token"
# Swagger UI will show a login button automatically!
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

# ── Password helpers ──────────────────────────────────────────────────────────
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

# ── Token helpers ─────────────────────────────────────────────────────────────
def create_access_token(data: dict, expires_minutes: int = 30) -> str:
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes=expires_minutes)
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)

# ── Dependency: get current user from token ───────────────────────────────────
async def get_current_user_api(
    token: str = Depends(oauth2_scheme),   # ← FastAPI extracts Bearer token
    db: Session = Depends(get_db)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()
    if user is None or not user.is_active:
        raise credentials_exception
    return user

# ── Dependency: require active user ──────────────────────────────────────────
async def get_current_active_user(current_user: User = Depends(get_current_user_api)) -> User:
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user
```

```python
# routers/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm  # ← Standard login form
from sqlalchemy.orm import Session
from validations import BaseModel
from database.connection import get_db
from database.db_models import User
from security.auth import verify_password, create_access_token, hash_password

router = APIRouter(prefix="/auth", tags=["Authentication"])


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


# LOGIN — standard form-data (not JSON!)
@router.post("/token", response_model=TokenResponse)
async def login(
        form_data: OAuth2PasswordRequestForm = Depends(),  # ← username + password form
        db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}


# REGISTER
@router.post("/register", status_code=201)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password)
    )
    db.add(new_user)
    db.commit()
    return {"message": "User created successfully"}


# ME — get current user info
@router.get("/me")
async def get_me(current_user: User = Depends(get_current_active_user)):
    return {"id": current_user.id, "email": current_user.email, "name": current_user.name}
```

---

### 3. 🛡️ RBAC — Role-Based Access Control

**WHY companies care:** Every real app has different permission levels (user, admin, superadmin). Interviewers ask: *"How would you implement role-based access control in FastAPI?"*

```python
# database/db_models.py — add role to User
from sqlalchemy import Enum
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    MODERATOR = "moderator"
    ADMIN = "admin"

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    role = Column(Enum(UserRole), default=UserRole.USER)   # ← Add role field
```

```python
# security/permissions.py — role permission dependencies
from fastapi import Depends, HTTPException, status
from database.db_models import User, UserRole
from security.auth import get_current_active_user

def require_role(*allowed_roles: UserRole):
    """
    Factory function — creates a dependency that checks role.
    Usage: Depends(require_role(UserRole.ADMIN))
    """
    async def role_checker(current_user: User = Depends(get_current_active_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access requires role: {[r.value for r in allowed_roles]}"
            )
        return current_user
    return role_checker

# Convenience shortcuts
require_admin = require_role(UserRole.ADMIN)
require_moderator_or_admin = require_role(UserRole.MODERATOR, UserRole.ADMIN)
```

```python
# Usage in routes — clean and readable!
from security.permissions import require_admin, require_moderator_or_admin

@router.get("/admin/users")
async def list_all_users(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin)           # ← Only admins
):
    return db.query(User).all()

@router.delete("/admin/users/{user_id}")
async def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)       # ← Only admins
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": f"User {user_id} deleted by {admin.email}"}

@router.put("/posts/{post_id}/approve")
async def approve_post(
    post_id: int,
    moderator: User = Depends(require_moderator_or_admin)  # ← Mods OR admins
):
    return {"message": f"Post {post_id} approved by {moderator.email}"}
```

---

### 4. ⏱️ Rate Limiting with SlowAPI

**WHY companies care:** Every public API needs rate limiting to prevent abuse. Interviewers ask: *"How do you prevent a single client from hammering your API with 10,000 requests?"*

```bash
pip install slowapi
```

```python
# main.py — add rate limiting globally
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Limiter uses client IP address by default
limiter = Limiter(key_func=get_remote_address)
app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
```

```python
# Usage in routes
from slowapi import Limiter
from slowapi.util import get_remote_address
from fastapi import Request

limiter = Limiter(key_func=get_remote_address)

# 5 requests per minute per IP
@app.get("/api/search")
@limiter.limit("5/minute")
async def search(request: Request, q: str):
    return {"results": []}

# 100 requests per hour per IP
@app.get("/api/data")
@limiter.limit("100/hour")
async def get_data(request: Request):
    return {"data": []}

# 1000 per day for authenticated users (by user ID instead of IP)
def get_user_id(request: Request):
    return request.state.user_id   # Set this in auth middleware

user_limiter = Limiter(key_func=get_user_id)

@app.get("/api/premium")
@user_limiter.limit("1000/day")
async def premium_data(request: Request, user=Depends(get_current_user_api)):
    return {"data": "premium content"}
```

---

### 5. 🔢 API Versioning

**WHY companies care:** APIs evolve, but old clients still use the old version. Interviewers ask: *"How do you version your FastAPI API without breaking existing clients?"*

**Option A: URL Prefix versioning (most common)**
```python
# main.py
from fastapi import FastAPI
from routers.v1 import users as users_v1
from routers.v2 import users as users_v2

app = FastAPI()

# v1 routes — old clients still work
app.include_router(users_v1.router, prefix="/api/v1")

# v2 routes — new clients use this
app.include_router(users_v2.router, prefix="/api/v2")

# Result:
# GET /api/v1/users/  → old behavior
# GET /api/v2/users/  → new behavior
```

```python
# routers/v1/users.py — old version
from fastapi import APIRouter
router = APIRouter(prefix="/users", tags=["Users v1"])

@router.get("/")
async def list_users_v1():
    return [{"id": 1, "name": "John"}]    # Simple response

# routers/v2/users.py — new version with more data
from fastapi import APIRouter
router = APIRouter(prefix="/users", tags=["Users v2"])

@router.get("/")
async def list_users_v2():
    return [{"id": 1, "name": "John", "email": "john@test.com", "role": "user"}]  # Richer response
```

**Option B: Header versioning**
```python
from fastapi import Header, HTTPException

@app.get("/api/users")
async def list_users(api_version: str = Header(default="1")):
    if api_version == "1":
        return [{"id": 1, "name": "John"}]
    elif api_version == "2":
        return [{"id": 1, "name": "John", "email": "john@test.com"}]
    raise HTTPException(status_code=400, detail=f"Unsupported API version: {api_version}")
```

---

### 6. 🏗️ Repository + Service Layer Pattern

**WHY companies care:** In real teams, business logic must be separated from database code. Interviewers ask: *"How do you structure your FastAPI project to keep it maintainable?"*

```
Pattern:
  Router (HTTP) → Service (Business Logic) → Repository (Database)

  Router:     "POST /users/ received"
  Service:    "Validate business rules, hash password"
  Repository: "INSERT INTO users ..."
```

```python
# repositories/user_repository.py — ONLY database operations
from sqlalchemy.orm import Session
from database.db_models import User
from typing import Optional, List

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self.db.query(User).filter(User.id == user_id).first()

    def get_by_email(self, email: str) -> Optional[User]:
        return self.db.query(User).filter(User.email == email).first()

    def get_all(self, skip: int = 0, limit: int = 10) -> List[User]:
        return self.db.query(User).offset(skip).limit(limit).all()

    def create(self, name: str, email: str, hashed_password: str) -> User:
        user = User(name=name, email=email, hashed_password=hashed_password)
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def delete(self, user: User) -> None:
        self.db.delete(user)
        self.db.commit()

    def count(self) -> int:
        return self.db.query(User).count()
```

```python
# services/user_service.py — ONLY business logic
from fastapi import HTTPException
from repositories.user_repository import UserRepository
from security.auth import hash_password

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def get_user_or_404(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def register_user(self, name: str, email: str, password: str):
        # Business rule: email must be unique
        if self.repo.get_by_email(email):
            raise HTTPException(status_code=409, detail="Email already registered")
        # Business rule: hash password before storing
        hashed = hash_password(password)
        return self.repo.create(name=name, email=email, hashed_password=hashed)

    def delete_user(self, user_id: int, requester_id: int):
        user = self.get_user_or_404(user_id)
        # Business rule: can't delete yourself
        if user.id == requester_id:
            raise HTTPException(status_code=400, detail="Cannot delete your own account")
        self.repo.delete(user)
```

```python
# routers/users.py — ONLY HTTP handling
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from repositories.user_repository import UserRepository
from services.user_service import UserService
from security.auth import get_current_active_user

router = APIRouter(prefix="/users", tags=["Users"])

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    repo = UserRepository(db)
    return UserService(repo)

@router.post("/", status_code=201)
async def register(name: str, email: str, password: str,
                   service: UserService = Depends(get_user_service)):
    user = service.register_user(name, email, password)
    return {"id": user.id, "email": user.email}

@router.get("/{user_id}")
async def get_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.get_user_or_404(user_id)

@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int,
                      current_user=Depends(get_current_active_user),
                      service: UserService = Depends(get_user_service)):
    service.delete_user(user_id, requester_id=current_user.id)
```

---

### 7. 🔄 Access Token + Refresh Token Flow

**WHY companies care:** Short-lived access tokens + long-lived refresh tokens is the industry standard. Interviewers ask: *"How do you keep users logged in without re-entering their password every 30 minutes?"*

```python
# security/auth.py — add refresh token support
from validations import BaseModel


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


def create_tokens(user_id: int) -> TokenPair:
    access_token = create_access_token(
        {"sub": str(user_id), "type": "access"},
        expires_minutes=30  # Short-lived: 30 minutes
    )
    refresh_token = create_access_token(
        {"sub": str(user_id), "type": "refresh"},
        expires_minutes=60 * 24 * 7  # Long-lived: 7 days
    )
    return TokenPair(access_token=access_token, refresh_token=refresh_token)
```

```python
# routers/auth.py — login returns BOTH tokens
@router.post("/token", response_model=TokenPair)
async def login(form_data: OAuth2PasswordRequestForm = Depends(),
                db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect credentials")
    return create_tokens(user.id)    # ← Returns both tokens

# New endpoint: exchange refresh token for new access token
@router.post("/refresh", response_model=TokenPair)
async def refresh_token(refresh_token: str, db: Session = Depends(get_db)):
    credentials_exception = HTTPException(status_code=401, detail="Invalid refresh token")
    try:
        payload = jwt.decode(refresh_token, settings.secret_key, algorithms=[settings.algorithm])
        if payload.get("type") != "refresh":     # ← Must be refresh type
            raise credentials_exception
        user_id = int(payload.get("sub"))
    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise credentials_exception

    return create_tokens(user.id)    # ← Issue fresh token pair

# Client workflow:
# 1. Login → get access_token (30 min) + refresh_token (7 days)
# 2. Use access_token for all requests
# 3. When access_token expires (401) → POST /auth/refresh with refresh_token
# 4. Get new access_token + refresh_token
# 5. Repeat
```

---

### 8. 📄 Pagination — Offset and Cursor Based

**WHY companies care:** Every list endpoint needs pagination. Interviewers ask: *"What are the two types of pagination and when do you use each?"*

**Type 1: Offset Pagination (simple, most common)**

```python
from validations import BaseModel
from typing import List, TypeVar, Generic

T = TypeVar("T")


class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    per_page: int
    pages: int


@router.get("/users", response_model=PaginatedResponse)
async def list_users(
        page: int = 1,  # Page number (starts at 1)
        per_page: int = 10,  # Items per page (max 100)
        db: Session = Depends(get_db)
):
    per_page = min(per_page, 100)  # Cap at 100
    skip = (page - 1) * per_page

    total = db.query(User).count()
    users = db.query(User).offset(skip).limit(per_page).all()

    return PaginatedResponse(
        items=users,
        total=total,
        page=page,
        per_page=per_page,
        pages=(total + per_page - 1) // per_page  # ceiling division
    )
# GET /users?page=2&per_page=20
```

**Type 2: Cursor Pagination (for real-time feeds, infinite scroll)**
```python
from typing import Optional

@router.get("/feed")
async def get_feed(
    cursor: Optional[int] = None,   # ID of the last item seen
    limit: int = 10,
    db: Session = Depends(get_db)
):
    query = db.query(Post).order_by(Post.id.desc())
    if cursor:
        query = query.filter(Post.id < cursor)   # Get items BEFORE cursor

    posts = query.limit(limit + 1).all()         # Fetch one extra to check if more exist

    has_next = len(posts) > limit
    if has_next:
        posts = posts[:limit]

    next_cursor = posts[-1].id if has_next else None

    return {
        "items": posts,
        "next_cursor": next_cursor,    # Client sends this as cursor next time
        "has_next": has_next
    }
# GET /feed              → first page
# GET /feed?cursor=150   → next page (items with id < 150)
```

> 🔑 **When to use which:**
> - **Offset:** Simple list pages, admin panels, predictable data
> - **Cursor:** Infinite scroll, real-time feeds, large datasets

---

### 9. ❤️ Health Check Endpoint

**WHY companies care:** Load balancers, Kubernetes, and monitoring tools all call `/health` to know if your app is alive. It's one of the FIRST things companies set up. Interviewers ask: *"How do you implement health checks in FastAPI?"*

```python
# routers/health.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from database.connection import get_db
from datetime import datetime
import time

router = APIRouter(tags=["Health"])

# Simple ping — always returns 200 if app is running
@router.get("/ping")
async def ping():
    return {"status": "ok", "timestamp": datetime.utcnow().isoformat()}

# Full health check — checks DB, cache, etc.
@router.get("/health")
async def health_check(db: Session = Depends(get_db)):
    health = {"status": "healthy", "timestamp": datetime.utcnow().isoformat(), "checks": {}}

    # Check database
    try:
        start = time.time()
        db.execute(text("SELECT 1"))
        db_latency = round((time.time() - start) * 1000, 2)
        health["checks"]["database"] = {"status": "ok", "latency_ms": db_latency}
    except Exception as e:
        health["checks"]["database"] = {"status": "error", "detail": str(e)}
        health["status"] = "unhealthy"

    # Check other services (Redis, external APIs, etc.)
    # health["checks"]["redis"] = check_redis()

    # Return 503 if unhealthy
    if health["status"] == "unhealthy":
        from fastapi.responses import JSONResponse
        return JSONResponse(status_code=503, content=health)

    return health

# Include in main.py:
# app.include_router(health.router)
# Kubernetes readiness probe: GET /health → 200 means ready
# Kubernetes liveness probe:  GET /ping   → 200 means alive
```

---

### 10. ⚡ Async SQLAlchemy (Modern Production Pattern)

**WHY companies care:** Sync SQLAlchemy blocks the event loop. Modern production apps use async SQLAlchemy so database queries don't block other requests. Interviewers at modern companies ask: *"Do you use sync or async SQLAlchemy, and why?"*

```bash
pip install sqlalchemy asyncpg   # asyncpg = async PostgreSQL driver
```

```python
# database/async_connection.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# Note: postgresql+asyncpg:// instead of postgresql://
ASYNC_DATABASE_URL = "postgresql+asyncpg://user:pass@localhost/mydb"

async_engine = create_async_engine(ASYNC_DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(async_engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_async_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
```

```python
# Usage in routes — use await for ALL database operations
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

@router.get("/users/")
async def list_users(db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(User))          # ← await!
    return result.scalars().all()

@router.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_async_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/users/", status_code=201)
async def create_user(user_data: UserCreate, db: AsyncSession = Depends(get_async_db)):
    new_user = User(name=user_data.name, email=user_data.email)
    db.add(new_user)
    await db.commit()       # ← await!
    await db.refresh(new_user)  # ← await!
    return new_user
```

> 🔑 **Sync vs Async SQLAlchemy:**
> - **Sync:** Easier to write, blocks event loop during DB queries — fine for most apps
> - **Async:** Non-blocking, better throughput for high-concurrency apps, requires `await` everywhere

---

### 11. 🌐 httpx — Calling External APIs from FastAPI

**WHY companies care:** Most real apps call external services (payment gateways, weather APIs, email services). Interviewers ask: *"How do you call another API from inside a FastAPI endpoint?"*

```bash
pip install httpx
```

```python
# services/external_api.py
import httpx
from fastapi import HTTPException

# Sync client — for use in regular def endpoints
def get_weather(city: str) -> dict:
    with httpx.Client(timeout=10.0) as client:
        response = client.get(
            "https://api.weather.com/v1/current",
            params={"city": city, "key": "your-api-key"}
        )
        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Weather API unavailable")
        return response.json()

# Async client — for use in async def endpoints (recommended!)
async def get_weather_async(city: str) -> dict:
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            "https://api.weather.com/v1/current",
            params={"city": city, "key": "your-api-key"}
        )
        if response.status_code != 200:
            raise HTTPException(status_code=502, detail="Weather API unavailable")
        return response.json()
```

**Reuse a single client for performance (via lifespan):**
```python
# main.py — share a single httpx client across all requests
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create shared HTTP client on startup
    app.state.http_client = httpx.AsyncClient(timeout=30.0)
    yield
    # Close it on shutdown
    await app.state.http_client.aclose()

# Use in endpoint
@router.get("/weather/{city}")
async def weather(city: str, request: Request):
    client: httpx.AsyncClient = request.app.state.http_client
    response = await client.get(f"https://api.weather.com/{city}")
    return response.json()
```

**Calling another internal microservice:**
```python
@router.post("/order/{order_id}/ship")
async def ship_order(order_id: int, request: Request):
    client = request.app.state.http_client
    # Call the Shipping microservice
    resp = await client.post(
        "http://shipping-service:8001/shipments/",
        json={"order_id": order_id},
        headers={"X-Internal-Key": "service-secret"}
    )
    if resp.status_code != 201:
        raise HTTPException(status_code=502, detail="Shipping service error")
    return resp.json()
```

---

### 12. 🗄️ Redis Caching

**WHY companies care:** Database queries are slow. Caching frequently read data in Redis dramatically improves performance. Interviewers ask: *"How do you cache responses in FastAPI?"*

```bash
pip install redis[asyncio]
```

```python
# cache/redis_cache.py
import redis.asyncio as aioredis
import json
from typing import Optional, Any

redis_client: Optional[aioredis.Redis] = None

async def init_redis(redis_url: str = "redis://localhost:6379"):
    global redis_client
    redis_client = await aioredis.from_url(redis_url, decode_responses=True)

async def close_redis():
    if redis_client:
        await redis_client.aclose()

async def cache_get(key: str) -> Optional[Any]:
    data = await redis_client.get(key)
    return json.loads(data) if data else None

async def cache_set(key: str, value: Any, ttl_seconds: int = 300):
    await redis_client.setex(key, ttl_seconds, json.dumps(value))

async def cache_delete(key: str):
    await redis_client.delete(key)
```

```python
# main.py — init Redis in lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_redis("redis://localhost:6379")
    yield
    await close_redis()
```

```python
# Usage in routes — cache expensive DB queries
@router.get("/products/{product_id}")
async def get_product(product_id: int, db: Session = Depends(get_db)):
    cache_key = f"product:{product_id}"

    # Try cache first
    cached = await cache_get(cache_key)
    if cached:
        return cached    # ← Returns in milliseconds!

    # Cache miss — fetch from DB
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # Store in cache for 5 minutes
    product_data = {"id": product.id, "name": product.name, "price": product.price}
    await cache_set(cache_key, product_data, ttl_seconds=300)

    return product_data

# Invalidate cache when data changes
@router.put("/products/{product_id}")
async def update_product(product_id: int, data: ProductUpdate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(product, key, value)
    db.commit()
    await cache_delete(f"product:{product_id}")    # ← Bust the cache!
    return product
```

---

### 13. 📦 Pydantic v2 — Key Changes You MUST Know

**WHY companies care:** Pydantic v2 (released 2023) is now standard. It has breaking changes from v1. Interviewers will spot if you're using deprecated v1 syntax. *"Are you familiar with Pydantic v2?"*

```python
# ─── PYDANTIC V1 (old) vs V2 (current) ───────────────────────────────────────

# 1. Model serialisation
# v1 (deprecated):
user.dict()
user.json()

# v2 (correct):
user.model_dump()  # replaces .dict()
user.model_dump_json()  # replaces .json()
user.model_dump(exclude={"password"})  # exclude fields

# 2. Model copying
# v1 (deprecated):
user.copy(update={"name": "New"})

# v2 (correct):
user.model_copy(update={"name": "New"})

# 3. Validators
# v1 (deprecated):
from validations import validator


class User(BaseModel):
    name: str

    @validator("name")
    def validate_name(cls, v):
        return v.strip()


# v2 (correct):
from validations import field_validator, model_validator


class User(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        return v.strip()


# 4. ORM mode
# v1 (deprecated):
class UserResponse(BaseModel):
    class Config:
        orm_mode = True


# v2 (correct):
class UserResponse(BaseModel):
    model_config = {"from_attributes": True}  # replaces orm_mode


# 5. Schema extras
# v1 (deprecated):
class User(BaseModel):
    class Config:
        schema_extra = {"example": {"name": "John"}}


# v2 (correct):
from validations import ConfigDict


class User(BaseModel):
    model_config = ConfigDict(json_schema_extra={"example": {"name": "John"}})


# 6. Computed fields (new in v2!)
from validations import computed_field


class User(BaseModel):
    first_name: str
    last_name: str

    @computed_field  # ← This is new in Pydantic v2!
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
```

---

### 14. 🐳 Dockerizing a FastAPI Application

**WHY companies care:** Every company deploys with Docker. Interviewers ask: *"Can you walk me through your Dockerfile for a FastAPI app?"*

**`Dockerfile` (production-ready):**
```dockerfile
# Stage 1: Build dependencies
FROM python:3.12-slim AS builder

WORKDIR /app

# Install build tools
RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*

# Copy and install requirements first (Docker layer caching!)
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Stage 2: Final image (smaller)
FROM python:3.12-slim

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY . .

# Non-root user for security
RUN adduser --disabled-password --gecos "" appuser && chown -R appuser /app
USER appuser

EXPOSE 8000

# Run with gunicorn + uvicorn workers for production
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

**`docker-compose.yml` (app + database + Redis):**
```yaml
version: "3.9"

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://user:password@db:5432/mydb
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=your-secret-key-here
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_healthy
    volumes:
      - .:/app   # Remove this in production!

  db:
    image: postgres:15
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d mydb"]
      interval: 5s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

volumes:
  postgres_data:
  redis_data:
```

**Common Docker commands for FastAPI:**
```bash
# Build and run
docker compose up --build

# Run in background
docker compose up -d

# Run database migrations inside container
docker compose exec api alembic upgrade head

# View logs
docker compose logs -f api

# Shell into container
docker compose exec api bash
```

---

### ✅ Job Readiness Checklist

Before applying for a FastAPI developer role, make sure you can answer ALL of these:

**Core FastAPI:**
- [ ] Explain async/await and why FastAPI uses it
- [ ] Difference between `path`, `query`, and `body` parameters
- [ ] How dependency injection works and why it's useful
- [ ] What Pydantic does and why it's central to FastAPI
- [ ] How response models filter output data

**Database:**
- [ ] Set up SQLAlchemy with FastAPI from scratch
- [ ] Write Alembic migrations and apply them
- [ ] Explain sync vs async SQLAlchemy — when to use each

**Security:**
- [ ] Implement JWT auth with `OAuth2PasswordBearer`
- [ ] Implement RBAC with role-based dependencies
- [ ] Implement access + refresh token flow
- [ ] Hash passwords with bcrypt

**Production:**
- [ ] Write a rate-limiting setup with slowapi
- [ ] Version an API with URL prefixes
- [ ] Implement offset and cursor pagination
- [ ] Write a `/health` endpoint with DB check
- [ ] Cache with Redis and invalidate on update
- [ ] Call external APIs with httpx

**Architecture:**
- [ ] Explain Repository + Service pattern
- [ ] Structure a project with APIRouter across multiple files

**Testing:**
- [ ] Write unit tests with `TestClient`
- [ ] Override the `get_db` dependency in tests
- [ ] Write a `conftest.py` with shared fixtures

**DevOps:**
- [ ] Write a production Dockerfile for FastAPI
- [ ] Write a `docker-compose.yml` with app + DB + Redis
- [ ] Apply Alembic migrations in a Docker container

---

## Code Examples Comparison

### Example 1: Complete CRUD API

#### Django REST Framework

```python
# models.py
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    pages = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']

# serializers.py
from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'isbn', 'published_date', 'pages', 'created_at']
        read_only_fields = ['id', 'created_at']

# views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Book
from .serializers import BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save()

# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
```

#### FastAPI

```python
# main.py
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String, Date, DateTime
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
from validations import BaseModel
from datetime import datetime, date
from typing import List

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Models
class BookDB(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), index=True)
    author = Column(String(100))
    isbn = Column(String(13), unique=True, index=True)
    published_date = Column(Date)
    pages = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)


Base.metadata.create_all(bind=engine)


# Schemas
class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str
    published_date: date
    pages: int


class Book(BookCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# App
app = FastAPI()


@app.post("/api/books", response_model=Book)
async def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = BookDB(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@app.get("/api/books", response_model=List[Book])
async def list_books(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    books = db.query(BookDB).offset(skip).limit(limit).all()
    return books


@app.get("/api/books/{book_id}", response_model=Book)
async def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.put("/api/books/{book_id}", response_model=Book)
async def update_book(book_id: int, book: BookCreate, db: Session = Depends(get_db)):
    db_book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    for key, value in book.dict().items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)
    return db_book


@app.delete("/api/books/{book_id}")
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(BookDB).filter(BookDB.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    db.delete(db_book)
    db.commit()
    return {"message": "Book deleted"}
```

### Example 2: Authentication

#### Django REST Framework

```python
# authentication.py
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

# views.py
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def user_profile(request):
    return Response({
        'user_id': request.user.id,
        'username': request.user.username,
        'email': request.user.email
    })

# To get token
@api_view(['POST'])
def obtain_token(request):
    from django.contrib.auth import authenticate
    from rest_framework.authtoken.models import Token
    
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    
    if user:
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key})
    return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
```

#### FastAPI

```python
# security.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user_api(credentials: HTTPAuthCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return {"user_id": user_id}


# main.py
from fastapi import FastAPI
from validations import BaseModel

app = FastAPI()


class UserCredentials(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@app.post("/login", response_model=TokenResponse)
async def login(credentials: UserCredentials, db: Session = Depends(get_db)):
    # In real app, fetch user from database
    user = db.query(User).filter(User.username == credentials.username).first()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.id}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/profile")
async def user_profile(current_user: dict = Depends(get_current_user_api)):
    return {
        "user_id": current_user["user_id"],
        "message": "User profile retrieved successfully"
    }
```

---

## When to Use Which

### Use Django REST Framework When:

1. **Building Traditional Web Applications**
   - You need both frontend and backend
   - Admin interface is important
   - You want server-side rendering

2. **Large Monolithic Applications**
   - You need everything built-in
   - ORM, admin, auth, migrations
   - Team prefers batteries-included approach

3. **Complex Permission Systems**
   - Granular permission control needed
   - Object-level permissions required
   - Django's permission system is suitable

4. **Proven, Stable Solutions**
   - You need maximum maturity
   - Extensive third-party packages
   - Large community for support

5. **When ORM is Essential**
   - You're heavily reliant on Django ORM
   - Complex relationships and queries
   - Migrations are critical

6. **Job Market**
   - More available Django jobs currently
   - Large job market demand
   - Many existing Django projects

### Use FastAPI When:

1. **Building Modern APIs**
   - API-only services needed
   - No admin interface required
   - Focus on performance

2. **Microservices Architecture**
   - Small, focused services
   - High throughput required
   - Async/await is essential

3. **Real-time Applications**
   - WebSocket support needed
   - Real-time updates required
   - Low latency essential

4. **High-Performance Requirements**
   - Maximum speed needed
   - Async operations required
   - Handling concurrent requests

5. **Modern Python Features**
   - Type hints are important
   - Automatic documentation needed
   - Clean, minimal code preferred

6. **Rapid Prototyping**
   - Quick API development
   - Minimal boilerplate
   - Getting to production fast

7. **Greenfield Projects**
   - New projects where you control stack
   - Freedom to choose components
   - Flexibility in architecture

---

## Migration Guide: Django REST to FastAPI

### Step 1: Understand Your Current Architecture

```
Django REST Codebase Assessment:
├── Models → SQLAlchemy Models
├── Serializers → Pydantic Models
├── Views → FastAPI Path Operations
├── Permissions → Dependency Injection
├── Authentication → Custom Security
├── URLs → FastAPI Routes
└── Tests → pytest with TestClient
```

### Step 2: Setup FastAPI Project

```python
# project_structure
my_fastapi_app/
├── main.py
├── config.py
├── database.py
├── models/
│   └── db_models.py
├── schemas/
│   └── request_response.py
├── routes/
│   ├── __init__.py
│   └── books.py
├── dependencies.py
├── security.py
├── tests/
│   ├── test_books.py
│   └── conftest.py
└── requirements.txt
```

### Step 3: Convert Models

**Before (Django):**
```python
class Book(models.Model):
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
```

**After (FastAPI + SQLAlchemy):**
```python
class BookDB(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow)
```

### Step 4: Convert Serializers to Schemas

**Before (Django):**
```python
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title']
```

**After (FastAPI):**
```python
class BookCreate(BaseModel):
    title: str

class Book(BookCreate):
    id: int
```

### Step 5: Convert Views to Routes

**Before (Django):**
```python
class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
```

**After (FastAPI):**
```python
@app.get("/api/books")
async def list_books(db: Session = Depends(get_db)):
    return db.query(BookDB).all()
```

### Step 6: Handle Authentication

**Before (Django):**
```python
permission_classes = [IsAuthenticated]
```

**After (FastAPI):**
```python
def verify_token(credentials: HTTPAuthCredentials = Depends(security)):
    # Token verification logic
    pass

@app.get("/books")
async def get_books(token: str = Depends(verify_token)):
    pass
```

### Step 7: Database Setup

**Before (Django):**
```bash
python manage.py migrate
```

**After (FastAPI):**
```python
# main.py
Base.metadata.create_all(bind=engine)

# Or use Alembic for migrations
alembic upgrade head
```

### Step 8: Testing

**Before (Django):**
```python
from rest_framework.test import APITestCase

class BookTestCase(APITestCase):
    def test_list_books(self):
        response = self.client.get('/api/books/')
```

**After (FastAPI):**
```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_list_books():
    response = client.get("/api/books/")
```

---

## Performance Benchmarks

### Request Throughput

| Framework | Requests/sec | Notes |
|-----------|-------------|-------|
| FastAPI (Async) | 8,000+ | ASGI, async/await |
| FastAPI (Sync) | 4,000+ | Still faster than Django |
| Django REST (Gunicorn 4 workers) | 1,500-2,000 | WSGI-based |
| Django REST (Optimized) | 2,500-3,000 | With caching, optimization |

### Latency

| Framework | P95 Latency | Notes |
|-----------|------------|-------|
| FastAPI | 5-10ms | Low overhead |
| Django REST | 50-100ms | More overhead |

### Memory Usage

| Framework | Memory per Request | Notes |
|-----------|-------------------|-------|
| FastAPI | 2-5MB | Lightweight |
| Django REST | 10-20MB | More overhead |

**Note:** These are approximate benchmarks. Actual results depend on:
- Hardware and infrastructure
- Database queries
- Middleware complexity
- Caching strategies
- Optimization level

---

## Ecosystem and Community

### Django REST Framework

**Advantages:**
- ✅ Largest community in Python REST APIs
- ✅ Extensive third-party packages
- ✅ Abundant tutorials and courses
- ✅ Enterprise support available
- ✅ Proven in production at scale

**Resources:**
- Official documentation
- DRF Tutorial
- Two Scoops of Django book
- Courses: Udemy, Real Python, etc.

**Package Ecosystem:**
- drf-spectacular (OpenAPI generation)
- django-filter (filtering)
- djangorestframework-jwt (JWT)
- drf-yasg (Swagger/OpenAPI)
- django-cors-headers (CORS)
- django-ratelimit (Rate limiting)

### FastAPI

**Advantages:**
- ✅ Growing rapidly
- ✅ Modern, active development
- ✅ Excellent official documentation
- ✅ Modern Python features
- ✅ Built on proven tech (Starlette, Pydantic)

**Resources:**
- Official FastAPI documentation (excellent)
- Real Python tutorials
- YouTube channels
- GitHub discussions
- FastAPI courses emerging

**Package Ecosystem:**
- SQLAlchemy (ORM)
- Alembic (Migrations)
- Pydantic (Validation)
- python-jose (JWT)
- python-multipart (Form data)
- python-dotenv (Environment variables)
- httpx (Testing)
- databases (Async DB)

---

## Conclusion and Decision Matrix

### Decision Checklist

**Choose Django REST Framework if:**
- [ ] You're building a full-featured web application
- [ ] You need an admin interface
- [ ] You value stability and maturity
- [ ] Your team is familiar with Django
- [ ] You need maximum third-party support
- [ ] Complex permission systems are needed
- [ ] You're working on a legacy Django project

**Choose FastAPI if:**
- [ ] You're building a modern, pure API
- [ ] Performance is critical
- [ ] You need async/concurrent operations
- [ ] You want minimal setup and boilerplate
- [ ] Automatic documentation is important
- [ ] You're building microservices
- [ ] Real-time features are needed (WebSocket)
- [ ] You prefer modern Python features

### The Hybrid Approach

Many organizations use **both**:
- **Django + DRF** for complex monolithic applications and admin
- **FastAPI** for high-performance microservices and APIs
- Use them in the same architecture for different components

This provides the best of both worlds:
- Stability and completeness (Django)
- Performance and modernity (FastAPI)

---

## Quick Reference

### Django REST Framework Command Cheatsheet

```bash
# Create Django project
django-admin startproject myproject
cd myproject

# Create app
python manage.py startapp myapp

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Run tests
python manage.py test

# Collect static files
python manage.py collectstatic

# Create serializer
# (Manual in code)

# Create viewset
# (Manual in code)
```

### FastAPI Command Cheatsheet

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install FastAPI
pip install fastapi uvicorn[standard]

# Create main file
# (main.py)

# Run development server
uvicorn main:app --reload

# Run production server
uvicorn main:app --host 0.0.0.0 --port 8000

# Run tests
pytest

# Generate requirements
pip freeze > requirements.txt

# Install from requirements
pip install -r requirements.txt
```

---

## Resources for Learning

### Django REST Framework
- [Official Documentation](https://www.django-rest-framework.org/)
- [DRF Tutorials](https://www.django-rest-framework.org/tutorial/1-serialization/)
- [Two Scoops of Django](https://www.feldroy.com/books/two-scoops-of-django-3-x)
- Real Python Django tutorials
- Course: "Build REST APIs with Django REST Framework"

### FastAPI
- [Official FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Starlette Documentation](https://www.starlette.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- Real Python FastAPI tutorials
- Course: "Full Stack Python with FastAPI"

---

## Contact & Updates

This document is comprehensive as of **March 2026**. 

For the latest updates:
- FastAPI: https://github.com/tiangolo/fastapi
- Django REST Framework: https://github.com/encode/django-rest-framework

---

**Document Status:** ✅ Complete and Comprehensive  
**Last Review:** March 12, 2026

