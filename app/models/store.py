from app.database import Base
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer, String

class Store(Base):
    __tablename__ = "store"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String(50),unique=True)
    address = mapped_column(String(50))
    phone = mapped_column(String(50))
