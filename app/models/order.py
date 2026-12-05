from app.database import Base
from sqlalchemy.orm import mapped_column
from sqlalchemy import Integer,ForeignKey,Boolean


class Order(Base):
    __tablename__ = "order"
    id = mapped_column(Integer,primary_key=True)
    owner_id = mapped_column(Integer,ForeignKey("customer.id"))
    goods_id = mapped_column(Integer,ForeignKey("goods.id"))
    sale = mapped_column(Integer)
    completed = mapped_column(Boolean,default=False)