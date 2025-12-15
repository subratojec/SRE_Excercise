from sqlalchemy import Column, Integer, String, Numeric
from app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    rollno = Column(String(100),nullable=False, unique=True)
    name = Column(String(100),nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    age = Column(Integer,nullable = False)
    cgpa = Column(Numeric(3,2), nullable= False)
    department = Column(String(100), nullable=False)
    yoad= Column(Integer, nullable=False) # year of admission