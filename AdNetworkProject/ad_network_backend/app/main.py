from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .database import Base, engine
from .routes import auth_routes, advertiser_routes, publisher_routes, admin_routes, ad_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/storage", StaticFiles(directory="storage"), name="storage")

app.include_router(auth_routes.router)
app.include_router(advertiser_routes.router)
app.include_router(publisher_routes.router)
app.include_router(admin_routes.router)
app.include_router(ad_routes.router)
