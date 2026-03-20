from sqlmodel import SQLModel, Session, create_engine
from app.config import DATABASE_URL

# Import all models so SQLModel registers them
from app.auth.models import AdminUser  # noqa: F401
from app.store.models import Store  # noqa: F401
from app.menu.models import MenuCategory, MenuItem  # noqa: F401
from app.table.models import Table, TableGroup, TableSession  # noqa: F401
from app.order.models import Order, OrderItem  # noqa: F401
from app.cart.models import CartItem, CartLock  # noqa: F401

connect_args = {"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
