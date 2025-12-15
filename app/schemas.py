from pydantic import BaseModel, EmailStr, ConfigDict
from typing import Optional


# 1️⃣ Base schema (shared fields)
class StudentBase(BaseModel):
    name: str
    rollno: str
    email: EmailStr
    age: int
    cgpa: float
    department: str
    yoad: int   # year of admission


# 2️⃣ Schema for creating a student
class StudentCreate(StudentBase):
    pass


# 3️⃣ Schema for updating a student (all fields optional)
class StudentUpdate(BaseModel):
    name: Optional[str] = None
    rollno: Optional[str] = None
    email: Optional[EmailStr] = None
    age: Optional[int] = None
    cgpa: Optional[int] = None
    department: Optional[str] = None
    yoad: Optional[int] = None


# 4️⃣ Schema for API response
class StudentResponse(StudentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
    # class Config:
    #     from_attributes = True  # SQLAlchemy compatibility
