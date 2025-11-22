from pydantic import BaseModel
from typing import Optional

# Para crear usuarios (POST)
class UserCreateSchema(BaseModel):
    name: str
    username: str
    password: str

# Para actualizar usuarios (PUT) — todos opcionales
class UserUpdateSchema(BaseModel):
    name: Optional[str] = None
    username: Optional[str] = None
    password: Optional[str] = None

# Para devolver datos (GET)
class UserResponseSchema(BaseModel):
    id: int
    name: str
    username: str

    class Config:
        from_attributes = True

