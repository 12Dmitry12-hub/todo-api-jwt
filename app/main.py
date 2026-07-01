from fastapi import FastAPI

from app.database import Base, engine
from app.routers import auth, todos

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo REST API",
    description="FastAPI + SQLite Todo API with JWT authentication",
    version="1.0.0",
)

app.include_router(auth.router)
app.include_router(todos.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
