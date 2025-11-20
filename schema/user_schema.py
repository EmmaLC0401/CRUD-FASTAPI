from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
    name: str
    username: str
    password: str