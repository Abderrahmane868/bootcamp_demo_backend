from config.db import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Integer, String, ForeignKey, Text


class Note(Base) : 
    __tablename__ = "notes"
    id : Mapped[int] = mapped_column(Integer,primary_key=True, index=True) 
    title : Mapped[str] = mapped_column(String(50),nullable=False)
    description : Mapped[str] = mapped_column(Text,nullable=True)
    owner_id: Mapped[int] = mapped_column(Integer,ForeignKey("users.id"),index=True,nullable=False) 
    

    