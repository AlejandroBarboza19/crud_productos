from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path
from app.api.router import router
from app.core.database import Base, engine

app = FastAPI()
app.include_router(router)

Base.metadata.create_all(bind=engine)

@app.get("/", response_class=HTMLResponse)
def index():
    return Path("app/templates/index.html").read_text(encoding="utf-8")
