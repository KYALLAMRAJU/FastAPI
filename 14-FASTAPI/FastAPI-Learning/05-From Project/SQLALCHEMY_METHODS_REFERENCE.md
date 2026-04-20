# SQLAlchemy Methods Reference Guide (Polished)

---

## 1. Session Methods

| Method                | Description                                         | Example                        | Output Data Example |
|-----------------------|-----------------------------------------------------|---------------------------------|---------------------|
| `db.execute(stmt)`    | Execute a SQL statement, returns result object      | `db.execute(select(User))`      | `<CursorResult>`    |
| `db.add(obj)`         | Stage a new ORM object for insertion                | `db.add(new_user)`              | `None`              |
| `db.flush()`          | Send staged changes to DB, assign IDs, no commit    | `db.flush()`                    | `None`              |
| `db.commit()`         | Commit all staged changes to DB                     | `db.commit()`                   | `None`              |
| `db.rollback()`       | Undo all staged changes since last commit           | `db.rollback()`                 | `None`              |
| `db.refresh(obj)`     | Reload object from DB (after flush/commit)          | `db.refresh(new_user)`          | `None` (object updated) |
| `db.delete(obj)`      | Mark ORM object for deletion                        | `db.delete(wish)`               | `None` (deleted on commit) |
| `db.close()`          | Close the session                                   | `db.close()`                    | `None`              |
| `db.get(Model, pk)`   | Get object by primary key (shortcut)                | `db.get(User, 1)`               | `<User id=1 username='john'>` or `None` |

---

## 2. Result Fetching Methods

| Method                | Returns                        | Use Case                        | Example                                    | Output Data Example                                    | Plain English (When to Use)                                         |
|-----------------------|--------------------------------|----------------------------------|--------------------------------------------|--------------------------------------------------------|---------------------------------------------------------------------|
| `.scalar()`           | First column of first row      | Single value/ORM object          | `db.execute(select(User)).scalar()`         | `<User id=1 username='john'>` or `None`               | "Give me the first value — I don't care if there are more rows."    |
| `.scalar_one()`       | First column of first row      | Exactly 1 result, error if not   | `db.execute(select(User)).scalar_one()`     | `<User id=1 username='john'>` (error if 0 or >1)      | "There must be **exactly one** result — crash loudly if not."       |
| `.scalar_one_or_none()`| First col or None             | 0 or 1 result (unique lookup)    | `db.execute(select(User)).scalar_one_or_none()` | `<User id=1 username='john'>` or `None`           | "There must be **zero or one** result — crash if there are more."   |
| `.scalars()`          | Iterable of first column       | Multiple ORM objects             | `db.execute(select(User)).scalars()`        | `<ScalarResult>` (iterable)                            | "Give me all results as ORM objects — I'll loop through them."      |
| `.scalars().all()`    | List of ORM objects            | All rows as list                 | `db.execute(select(User)).scalars().all()`  | `[<User id=1>, <User id=2>]`                           | "Give me all rows as a list of ORM objects."                        |
| `.scalars().first()`  | First ORM object or None       | Just the first row               | `db.execute(select(User)).scalars().first()`| `<User id=1 username='john'>` or `None`               | "Give me the first ORM object — I don't care about the rest."       |
| `.first()`            | First row as tuple or None     | First row (raw tuple)            | `db.execute(select(User.id, User.username)).first()` | `(1, 'john')` or `None`                     | "Give me the first raw row as a tuple — ignore the rest."           |
| `.all()`              | List of tuples                 | All rows (raw tuples)            | `db.execute(select(User.id, User.username)).all()`  | `[(1, 'john'), (2, 'jane')]`                 | "Give me all rows as raw tuples."                                   |
| `.fetchone()`         | Next row as tuple or None      | Cursor-style row fetch           | `db.execute(select(User)).fetchone()`       | `(1, 'john')` or `None`                               | "Give me the next row cursor-style — I'll call this multiple times."|
| `.fetchmany(n)`       | List of next n rows            | Fetch in batches                 | `db.execute(select(User)).fetchmany(10)`    | `[(1, 'john'), (2, 'jane')]`                           | "Give me the next N rows in batches — useful for large datasets."   |
| `.fetchall()`         | All rows as list of tuples     | All rows (raw tuples)            | `db.execute(select(User)).fetchall()`       | `[(1, 'john'), (2, 'jane')]`                           | "Give me every remaining row as raw tuples."                        |
| `.mappings()`         | List of dicts                  | Dict-style access                | `db.execute(select(User)).mappings().all()` | `[{'id': 1, 'username': 'john'}]`                      | "Give me results as dicts — I want to access columns by name."      |

---

## 3. Query Building Methods

| Method/Call           | Description                                 | Example                                 | Output Data Example |
|-----------------------|---------------------------------------------|-----------------------------------------|---------------------|
| `select(Model)`       | SELECT * FROM table                         | `select(User)`                          | `Select` object, SQL: `SELECT * FROM users` |
| `select(Model.col)`   | SELECT specific column                      | `select(User.username)`                 | `Select` object, SQL: `SELECT users.username FROM users` |
| `.where(condition)`   | Add WHERE clause                            | `select(User).where(User.id == 1)`      | `Select` object, SQL: `... WHERE users.id = 1` |
| `.where(cond1, cond2)`| WHERE with AND (comma = AND)                | `select(Wish).where(Wish.user_id == 1, Wish.id == 2)` | `Select` object, SQL: `... WHERE wish.user_id = 1 AND wish.id = 2` |
| `.order_by(col)`      | ORDER BY column ASC                         | `select(User).order_by(User.username)`  | `Select` object, SQL: `... ORDER BY users.username ASC` |
| `.order_by(col.desc())`| ORDER BY column DESC                       | `select(User).order_by(User.id.desc())` | `Select` object, SQL: `... ORDER BY users.id DESC` |
| `.limit(n)`           | LIMIT n rows                                | `select(User).limit(10)`                | `Select` object, SQL: `... LIMIT 10` |
| `.offset(n)`          | OFFSET n rows (pagination)                  | `select(User).offset(20)`               | `Select` object, SQL: `... OFFSET 20` |
| `.join(Model)`        | JOIN another table                          | `select(Wish).join(User)`               | `Select` object, SQL: `... JOIN users ON wish.user_id = users.id` |
| `.filter(condition)`  | Alias for `.where()` (older style)          | `select(User).filter(User.id == 1)`     | `Select` object, SQL: `... WHERE users.id = 1` |
| `.distinct()`         | SELECT DISTINCT                             | `select(User.username).distinct()`      | `Select` object, SQL: `SELECT DISTINCT users.username FROM users` |

---

## 4. Column Condition Operators

| Operator/Call         | Description                                 | Example                                 | Output Data Example |
|-----------------------|---------------------------------------------|-----------------------------------------|---------------------|
| `==`                  | Equal to                                    | `User.id == 1`                          | SQL: `users.id = 1` |
| `!=`                  | Not equal to                                | `User.isactive != False`                | SQL: `users.isactive != false` |
| `>`                   | Greater than                                | `User.id > 5`                           | SQL: `users.id > 5` |
| `<`                   | Less than                                   | `User.id < 10`                          | SQL: `users.id < 10` |
| `>=`                  | Greater than or equal                       | `User.id >= 1`                          | SQL: `users.id >= 1` |
| `<=`                  | Less than or equal                          | `User.id <= 10`                         | SQL: `users.id <= 10` |
| `.in_([...])`         | IN list                                     | `User.id.in_([1, 2, 3])`                | SQL: `users.id IN (1, 2, 3)` |
| `.not_in([...])`      | NOT IN list                                 | `User.id.not_in([1, 2])`                | SQL: `users.id NOT IN (1, 2)` |
| `.is_(None)`          | IS NULL                                     | `User.bio.is_(None)`                    | SQL: `users.bio IS NULL` |
| `.is_not(None)`       | IS NOT NULL                                 | `User.bio.is_not(None)`                 | SQL: `users.bio IS NOT NULL` |
| `.like("pattern")`   | LIKE (case sensitive)                       | `User.username.like("test%")`          | SQL: `users.username LIKE 'test%'` |
| `.ilike("pattern")`  | LIKE (case insensitive)                     | `User.username.ilike("%test%")`        | SQL: `users.username ILIKE '%test%'` |
| `.contains("str")`   | LIKE %str%                                  | `User.username.contains("test")`       | SQL: `users.username LIKE '%test%'` |
| `.startswith("str")` | LIKE str%                                   | `User.username.startswith("test")`     | SQL: `users.username LIKE 'test%'` |
| `.endswith("str")`   | LIKE %str                                   | `User.username.endswith("test")`       | SQL: `users.username LIKE '%test'` |
| `.between(a, b)`      | BETWEEN a AND b                             | `User.id.between(1, 10)`                | SQL: `users.id BETWEEN 1 AND 10` |

---

## 5. Logical Operators

| Import                        | Operator/Call         | Description         | Example                                 | Output Data Example |
|-------------------------------|----------------------|---------------------|-----------------------------------------|---------------------|
| `from sqlalchemy import and_` | `and_(c1, c2)`       | AND two conditions  | `and_(User.id == 1, User.isactive == 1)`| SQL: `users.id = 1 AND users.isactive = 1` |
| `from sqlalchemy import or_`  | `or_(c1, c2)`        | OR two conditions   | `or_(User.id == 1, User.id == 2)`       | SQL: `users.id = 1 OR users.id = 2` |
| `from sqlalchemy import not_` | `not_(c)`            | NOT a condition     | `not_(User.isactive == True)`           | SQL: `NOT users.isactive = true` |

---

## 6. Aggregate Functions

| Function/Call                 | Description         | Example                                 | Output Data Example |
|-------------------------------|---------------------|-----------------------------------------|---------------------|
| `func.count(col)`             | COUNT rows          | `select(func.count(User.id))`           | `5` |
| `func.sum(col)`               | SUM values          | `select(func.sum(User.id))`             | `15` |
| `func.avg(col)`               | AVG values          | `select(func.avg(User.id))`             | `3.0` |
| `func.min(col)`               | MIN value           | `select(func.min(User.id))`             | `1` |
| `func.max(col)`               | MAX value           | `select(func.max(User.id))`             | `10` |

---

## 7. ORM Object Utility

| Method / Property             | Description         | Example                                 | Output Data Example |
|-------------------------------|---------------------|-----------------------------------------|---------------------|
| `obj.__dict__`                | All attributes as dict (includes SQLAlchemy internals) | `user.__dict__` | `{'_sa_instance_state': <...>, 'id': 1, 'username': 'john', ...}` |
| `obj.__table__.columns`       | All column definitions of the model | `for col in User.__table__.columns: print(col.name)` | `id, username, ...` |
| `{k: v for k,v in obj.__dict__.items() if not k.startswith('_')}` | Clean dict without internals | See below | `{'id': 1, 'username': 'john', ...}` |

**Clean print example:**
```python
user_dict = {k: v for k, v in user.__dict__.items() if not k.startswith('_')}
print(user_dict)
# {'id': 1, 'username': 'c7v4c4', 'firstname': 'kalyan', ...}
```

---

## 8. Relationship List Methods

| Method/Call                   | Description         | Example                                 | Output Data Example |
|-------------------------------|---------------------|-----------------------------------------|---------------------|
| `.clear()`                    | Remove all items from relationship list | `wish.wish_list.clear()` | `None` (wish_list becomes empty) |
| `.extend([...])`              | Add multiple items to relationship list | `wish.wish_list.extend([item1, item2])` | `None` (wish_list now has item1, item2, ...) |
| `.append(obj)`                | Add a single item to relationship list | `wish.wish_list.append(new_item)` | `None` (wish_list now includes new_item) |
| `.remove(obj)`                | Remove a specific item from relationship list | `wish.wish_list.remove(item)` | `None` (wish_list no longer has item) |

---

## 9. Quick Reference — Which Method to Use?

| Scenario | Method to Use |
|----------|---------------|
| Get one user by unique ID | `.scalar_one_or_none()` |
| Get all users | `.scalars().all()` |
| Get first matching user | `.scalars().first()` |
| Get a count (number) | `.scalar()` |
| Get just a username (string) | `.scalar()` |
| Get one result, error if more | `.scalar_one()` |
| Get all results as list of dicts | `.mappings().all()` |
| Insert a new record | `db.add(obj)` + `db.commit()` |
| Update an existing record | Fetch → modify fields → `db.commit()` |
| Delete a record | `db.delete(obj)` + `db.commit()` |
| Stage changes without saving | `db.flush()` |
| Reload object from DB | `db.refresh(obj)` |

---

## 10. Full Example — All Operations Together

```python
from sqlalchemy import select, and_, or_, func
from sqlalchemy.orm import Session
import models

def example_operations(db: Session):
    # ── SELECT ALL ─────────────────────────────────────────────────────────────
    users = db.execute(select(models.User)).scalars().all()

    # ── SELECT ONE BY ID ───────────────────────────────────────────────────────
    user = db.execute(select(models.User).where(models.User.id == 1)).scalar_one_or_none()

    # ── SELECT WITH AND ────────────────────────────────────────────────────────
    wish = db.execute(
        select(models.Wish).where(
            models.Wish.user_id == 1,
            models.Wish.id == 2
        )
    ).scalar_one_or_none()

    # ── SELECT WITH OR ─────────────────────────────────────────────────────────
    users = db.execute(
        select(models.User).where(or_(models.User.id == 1, models.User.id == 2))
    ).scalars().all()

    # ── COUNT ──────────────────────────────────────────────────────────────────
    count = db.execute(select(func.count(models.User.id))).scalar()

    # ── ORDER BY ───────────────────────────────────────────────────────────────
    users = db.execute(select(models.User).order_by(models.User.id.desc())).scalars().all()

    # ── LIMIT + OFFSET (pagination) ────────────────────────────────────────────
    users = db.execute(select(models.User).limit(10).offset(0)).scalars().all()

    # ── INSERT ─────────────────────────────────────────────────────────────────
    new_user = models.User(username="newuser", firstname="New", lastname="User",
                           password="pass", confirmed_password="pass", bio="bio")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # ── UPDATE ─────────────────────────────────────────────────────────────────
    user = db.execute(select(models.User).where(models.User.id == 1)).scalar_one_or_none()
    if user:
        user.bio = "Updated bio"
        db.commit()
        db.refresh(user)

    # ── DELETE ─────────────────────────────────────────────────────────────────
    user = db.execute(select(models.User).where(models.User.id == 1)).scalar_one_or_none()
    if user:
        db.delete(user)
        db.commit()
```
