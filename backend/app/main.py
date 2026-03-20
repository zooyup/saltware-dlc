from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.database import create_db_and_tables
from app.auth.routes import router as auth_router
from app.store.routes import router as store_router
from app.menu.routes import router as menu_router
from app.table.routes import router as table_router
from app.order.routes import router as order_router
from app.cart.routes import router as cart_router
from app.sse.routes import router as sse_router

app = FastAPI(title="Table Order API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(store_router, prefix="/api/v1/stores", tags=["stores"])
app.include_router(menu_router, prefix="/api/v1/menus", tags=["menus"])
app.include_router(table_router, prefix="/api/v1/tables", tags=["tables"])
app.include_router(order_router, prefix="/api/v1/orders", tags=["orders"])
app.include_router(cart_router, prefix="/api/v1/cart", tags=["cart"])
app.include_router(sse_router, prefix="/api/v1/sse", tags=["sse"])


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}
