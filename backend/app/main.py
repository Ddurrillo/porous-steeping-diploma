from fastapi import FastAPI
from .api import auth
from .db import base
from .db.session import engine

# создаём таблицы автоматически (для dev) — в проде используйте Alembic
base.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(auth.router, prefix="/api")

@app.get("/api/client-data")
def client_data(user = Depends(auth.deps.role_required("client"))):
    return {"message": f"Hello client {user.email}"}

@app.get("/api/employee-data")
def employee_data(user = Depends(auth.deps.role_required("employee"))):
    return {"message": f"Hello employee {user.email}"}