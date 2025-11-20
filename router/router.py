from fastapi import APIRouter, HTTPException, status
from schema.user_schema import UserSchema
# importar desde la base de datos:
from config.db import conn
from model.users import users
from sqlalchemy import insert

user = APIRouter()

@user.get("/")
def root():
    return {"message": "main_router fastAPI"}

@user.post("/api/user", status_code=status.HTTP_201_CREATED)
def create_user(data_user: UserSchema):
    try:
        # Pydantic v2 -> model_dump()
        new_user = data_user.model_dump()

        # Ejecutar dentro de una transacción y desempaquetar el dict
        with conn.begin():
            conn.execute(insert(users).values(**new_user))

        return {"status": "success"}
    except Exception as e:
        # útil en desarrollo para ver la causa; en producción no muestres str(e)
        raise HTTPException(status_code=500, detail=str(e))

