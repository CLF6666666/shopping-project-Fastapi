from app.database import Base
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer, String, Float, ForeignKey


class Goods(Base):
    __tablename__ = "goods"
    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String(50),unique=True)
    price = mapped_column(Float)
    quantity = mapped_column(Integer)
    store_id = mapped_column(Integer,ForeignKey("store.id"))