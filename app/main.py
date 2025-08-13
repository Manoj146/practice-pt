from fastapi import FastAPI
from . import database, models, auth, url_routes

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="URL Shortener API")

app.include_router(auth.router)
app.include_router(url_routes.router)
