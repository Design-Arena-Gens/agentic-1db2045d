from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from .config import settings
from .database import Base, engine
from .routers import auth, shops, products, inquiries, favorites, utils

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(shops.router)
app.include_router(products.router)
app.include_router(inquiries.router)
app.include_router(favorites.router)
app.include_router(utils.router)

@app.get("/")
def root():
    return {"name": settings.app_name, "env": settings.environment}
