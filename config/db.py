#conexion a MYSQL
from sqlalchemy import create_engine, MetaData

#CREAR MOTOR DE BASES DE DATOS
engine = create_engine("mysql+pymysql://root:elc20080104@localhost:3306/crud_fastapi")

conn = engine.connect()

meta_data = MetaData()