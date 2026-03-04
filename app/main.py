import os
from fastapi import FastAPI
from app.controllers.employee_controller import router as employee_router
from app.controllers.department_controller import router as department_router
from app.db import engine, Base
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Employee CRUD (async)")
app.include_router(employee_router)
app.include_router(department_router)


@app.on_event("startup")
async def startup_event():
    # create tables if not exist
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=int(os.getenv("PORT", 8000)), reload=True)
