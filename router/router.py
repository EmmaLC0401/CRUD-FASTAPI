from fastapi import APIRouter, HTTPException, status
from schema.user_schema import UserSchema
# importar desde la base de datos:
from config.db import conn
from model.users import users
from sqlalchemy import insert
from werkzeug.security import generate_password_hash, check_password_hash

user = APIRouter()

@user.get("/")
def root():
    return {"message": "main_router fastAPI"}


#obtener usuarios:
@user.get("/api/user")
def get_users():
    result = conn.execute(users.select()).fetchall()
    users_list = [dict(row._mapping) for row in result]
    return users_list


#crear usuarios:
@user.post("/api/user", status_code=status.HTTP_201_CREATED)
def create_user(data_user: UserSchema):
    try:
        # Pydantic v2 -> model_dump()
        new_user = data_user.model_dump()
        new_user["password"] = generate_password_hash(data_user.password, "pbkdf2:sha256:30", 30)
        # Ejecutar dentro de una transacción y desempaquetar el dict
        with conn.begin():
            conn.execute(insert(users).values(**new_user))

        return {"status": "success"}
    except Exception as e:
        # útil en desarrollo para ver la causa; en producción no muestres str(e)
        raise HTTPException(status_code=500, detail=str(e))

