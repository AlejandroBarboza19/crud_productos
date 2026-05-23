from sqlalchemy import Column, Integer, String
from app.core.database import Base

class Productos(Base):
    __tablename__ = "productos"
    
    id = Column(Integer,primary_key=True,index=True)
    nombre = Column(String(100))
    precio = Column(Integer)
    