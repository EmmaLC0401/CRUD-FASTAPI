#conexion a MYSQL
from sqlalchemy import create_engine, MetaData

# Crear motor de base de datos (engine)
engine = create_engine(
    "mysql+pymysql://root:----------@localhost:---------/crud_fastapi",future=True
)

# Todas las conexiones las manejará FastAPI con engine.begin() o engine.connect()

meta_data = MetaData()
