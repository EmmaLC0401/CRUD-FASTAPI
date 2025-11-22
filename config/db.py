#conexion a MYSQL
from sqlalchemy import create_engine, MetaData

# Crear motor de base de datos (engine)
engine = create_engine(
    "mysql+pymysql://root:elc20080104@localhost:3306/crud_fastapi",
    future=True
)

# Ya NO creamos conn = engine.connect() (¡ese era el problema!)
# Todas las conexiones las manejará FastAPI con engine.begin() o engine.connect()

meta_data = MetaData()
