from fastapi import APIRouter, Depends, HTTPException,status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Student
from app.schemas import *
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    logger.info("Creating student with email=%s",student.email)
    db_student = Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    logger.info("Getting student with id=%s",student_id)
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        logger.warning("Student not found id=%s",student_id)
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/{student_id}", response_model = StudentResponse)
def update_student(
        student_id : int,
        student_update: StudentUpdate,
        db: Session = Depends(get_db),
        ):
    logger.info("Updating student id=%s", student_id)
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    for field, value in student_update.dict(exclude_unset=True).items():
        setattr(student, field, value)
    db.commit()
    db.refresh(student)
    return student

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    logger.warning("Deleting student id=%s", student_id)
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()