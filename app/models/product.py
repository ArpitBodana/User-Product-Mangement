from app.database.connection import Base
from sqlalchemy import Column, Float,String,Integer,ForeignKey


class Products(Base):
    __tablename__ = "products"
    __table_args__ = {"schema": "fastapi"}

    id = Column(Integer, primary_key=True,index=True)
    name = Column(String(250),nullable=False)
    description = Column(String(500))
    price = Column(Float,nullable=False)

    user_id = Column(Integer, ForeignKey("fastapi.users.id"), nullable=False)