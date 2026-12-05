from app.database import Base
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer,String


class Customer(Base):
    __tablename__ = "customer"
    id = mapped_column(Integer, primary_key=True)
    customer_name = mapped_column(String(50),unique=True)
    email = mapped_column(String(120),unique=True)
    hashed_password = mapped_column(String(128),unique=True)