from fastapi import FastAPI
from .controllers.employee_controller import router as employee_router
from .db import engine, Base

app = FastAPI(title="Employee Service")


@app.on_event("startup")
def on_startup():
    # Create tables if they don't exist. In production use migrations.
    Base.metadata.create_all(bind=engine)


app.include_router(employee_router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
