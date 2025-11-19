from fastapi import APIRouter

user = APIRouter()

@user.get("/")
def root():
    return {"message":"main_router fastAPI"}

#ruta para introducir nuevos usuarios (es necesario crear un user_schema.py en la carpeta schema para modelado de datos)

