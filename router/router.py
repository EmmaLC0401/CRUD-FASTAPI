from fastapi import APIRouter, HTTPException, status, Response
from typing import List

# esquemas nuevos (asegúrate de haberlos creado en schema/user_schema.py)
from schema.user_schema import (
    UserCreateSchema,
    UserUpdateSchema,
    UserResponseSchema,
)

# importar engine desde config.db (no usar conn global)
from config.db import engine
from model.users import users
from sqlalchemy import insert, update, delete, select
from werkzeug.security import generate_password_hash

user = APIRouter()


@user.get("/")
def root():
    return {"message": "main_router fastAPI"}


# obtener usuarios (response_model: lista de UserResponseSchema)
@user.get("/api/user", response_model=List[UserResponseSchema])
def get_users():
    try:
        with engine.connect() as conn:
            result = conn.execute(select(users)).all()
            users_list = [dict(row._mapping) for row in result]
        return users_list
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# solicitar un unico usuario segun su ID (response_model: UserResponseSchema)
@user.get("/api/user/{user_id}", response_model=UserResponseSchema)
def get_user(user_id: str):
    try:
        with engine.connect() as conn:
            result = conn.execute(select(users).where(users.c.id == user_id)).first()
            if not result:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
            return dict(result._mapping)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# crear usuarios: recibe UserCreateSchema
@user.post("/api/user", status_code=status.HTTP_201_CREATED)
def create_user(data_user: UserCreateSchema):
    try:
        new_user = data_user.model_dump()
        # hashear password antes de guardar
        new_user["password"] = generate_password_hash(new_user["password"], "pbkdf2:sha256:30", 30)

        with engine.begin() as conn:
            conn.execute(insert(users).values(**new_user))

        return {"status": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# actualizar un usuario (PUT) -> recibe UserUpdateSchema, devuelve UserResponseSchema
@user.put("/api/user/{user_id}", response_model=UserResponseSchema)
def update_user(user_id: str, data_user: UserUpdateSchema):
    try:
        # obtener solo campos enviados (no sobrescribir con None)
        payload = {k: v for k, v in data_user.model_dump().items() if v is not None}

        if "password" in payload:
            payload["password"] = generate_password_hash(payload["password"], "pbkdf2:sha256:30", 30)

        if not payload:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No fields to update")

        # ejecutar UPDATE en transacción aislada y comprobar rowcount
        with engine.begin() as conn:
            result = conn.execute(
                update(users).where(users.c.id == user_id).values(**payload)
            )
            if result.rowcount == 0:
                # rollback implícito al salir del with
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        # traer el usuario actualizado (fuera de la transacción)
        with engine.connect() as conn:
            updated = conn.execute(select(users).where(users.c.id == user_id)).first()
            if not updated:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found after update")
            return dict(updated._mapping)

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# eliminar un usuario (DELETE)
@user.delete("/api/user/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: str):
    try:
        with engine.begin() as conn:
            result = conn.execute(delete(users).where(users.c.id == user_id))
            if result.rowcount == 0:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

        return Response(status_code=status.HTTP_204_NO_CONTENT)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

