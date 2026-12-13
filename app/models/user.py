from app.database.connection import Base
from sqlalchemy import Column, Integer,String

class User(Base):

    __tablename__ = "users"
    __table_args__ = {"schema": "fastapi"}
    id = Column(Integer,primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(80),unique=True,index=True)
    password= Column(String(255), nullable=False)