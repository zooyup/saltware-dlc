import time
from typing import Optional
from datetime import datetime, timedelta
from jose import jwt, JWTError
import bcrypt
from app.config import (
    SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_HOURS,
    SUPER_ADMIN_USERNAME, SUPER_ADMIN_PASSWORD,
    LOGIN_MAX_ATTEMPTS, LOGIN_LOCKOUT_SECONDS,
)

_login_attempts: dict[str, dict] = {}


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=ACCESS_TOKEN_EXPIRE_HOURS)
    to_encode["exp"] = expire
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> Optional[dict]:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None


def check_login_attempts(identifier: str) -> bool:
    record = _login_attempts.get(identifier)
    if not record:
        return True
    if record["count"] >= LOGIN_MAX_ATTEMPTS:
        elapsed = time.time() - record["last_attempt"]
        if elapsed < LOGIN_LOCKOUT_SECONDS:
            return False
        _login_attempts.pop(identifier, None)
    return True


def record_login_failure(identifier: str):
    record = _login_attempts.get(identifier)
    if record:
        record["count"] += 1
        record["last_attempt"] = time.time()
    else:
        _login_attempts[identifier] = {"count": 1, "last_attempt": time.time()}


def reset_login_attempts(identifier: str):
    _login_attempts.pop(identifier, None)


def authenticate_super_admin(username: str, password: str) -> Optional[str]:
    if username == SUPER_ADMIN_USERNAME and password == SUPER_ADMIN_PASSWORD:
        return create_access_token({"sub": username, "role": "super_admin"})
    return None


def authenticate_admin(session, store_code: str, username: str, password: str) -> Optional[str]:
    from sqlmodel import select
    from app.store.models import Store
    from app.auth.models import AdminUser

    store = session.exec(select(Store).where(Store.store_code == store_code)).first()
    if not store:
        return None
    if not store.is_active:
        return "inactive"

    admin = session.exec(
        select(AdminUser).where(
            AdminUser.store_id == store.id,
            AdminUser.username == username,
        )
    ).first()
    if not admin:
        return None
    if not verify_password(password, admin.password_hash):
        return None

    return create_access_token({
        "sub": username,
        "role": "admin",
        "store_id": store.id,
    })


def authenticate_table(session, store_code: str, table_number: int, password: str) -> Optional[str]:
    from sqlmodel import select
    from app.store.models import Store
    from app.table.models import Table

    store = session.exec(select(Store).where(Store.store_code == store_code)).first()
    if not store:
        return None
    if not store.is_active:
        return "inactive"

    table = session.exec(
        select(Table).where(Table.store_id == store.id, Table.table_number == table_number)
    ).first()
    if not table:
        return None
    if not verify_password(password, table.password_hash):
        return None

    return create_access_token({
        "sub": f"table-{table.id}",
        "role": "table",
        "store_id": store.id,
        "table_id": table.id,
        "group_id": table.group_id,
    })
