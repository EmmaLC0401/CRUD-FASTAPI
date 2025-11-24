from sqlalchemy import Table, Column
from sqlalchemy.sql.sqltypes import Integer, String
from config.db import engine, meta_data

#crear tabla
users = Table("users", meta_data,
              Column("id", Integer, primary_key=True, autoincrement=True),
              Column("name", String(255), nullable=False),
              Column("username", String(255), nullable=False),
              Column("password", String(255), nullable=False))

#ejecutar tabla en mysql
meta_data.create_all(engine)
