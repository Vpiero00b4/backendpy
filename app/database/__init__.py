# app/database/__init__.py
import urllib
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# =========================
# Configuración principal
# =========================
server = "DESKTOP-LBU0ULR\\MSSQLSERVERVP"
database = "LibreriaSA"
driver = "ODBC Driver 17 for SQL Server"
# Escapar caracteres especiales en la conexión
params = urllib.parse.quote_plus(
    f"DRIVER={driver};SERVER={server};DATABASE={database};Trusted_Connection=yes;"
)

# URL de conexión usando pyodbc
DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

# =========================
# Crear motor y sesión
# =========================
engine = create_engine(DATABASE_URL, echo=True, future=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

# =========================
# Base declarativa única
# =========================
Base = declarative_base()

# =========================
# Función helper para FastAPI
# =========================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# =========================
# Nota para futuro:
# Para múltiples tiendas o bases de datos, puedes crear otros
# engines y SessionLocal con su propia URL de conexión y usar
# diferentes dependencias en FastAPI.
# =========================
