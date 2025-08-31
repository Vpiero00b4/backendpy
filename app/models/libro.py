from sqlalchemy import Column, Integer, String, Float, Boolean
from app.database import Base

class Libro(Base):
    __tablename__ = "libros"
    __table_args__ = {"extend_existing": True}  # <-- evita el error

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descripcion = Column(String)
    precio = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    activo = Column(Boolean, default=True)
