from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from database import get_db
from models import Teacher
from schemas import TeacherCreate, TeacherResponse, TeacherListItem
from utils import hash_password, geocode_address

router = APIRouter()

@router.post("/", response_model=TeacherResponse, status_code=201)
def create_teacher(teacher: TeacherCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_teacher = db.query(Teacher).filter(Teacher.email == teacher.email).first()
    if existing_teacher:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password
    hashed_password = hash_password(teacher.password)
    
    # Geocode address
    full_address = f"{teacher.address_street}, {teacher.address_city}, {teacher.address_state}, {teacher.address_country} {teacher.address_zip}"
    latitude, longitude = geocode_address(full_address)
    
    # Create teacher record
    db_teacher = Teacher(
        full_name=teacher.full_name,
        email=teacher.email,
        password_hash=hashed_password,
        phone_number=teacher.phone_number,
        subjects=teacher.subjects,
        years_experience=teacher.years_experience,
        address_street=teacher.address_street,
        address_city=teacher.address_city,
        address_state=teacher.address_state,
        address_country=teacher.address_country,
        address_zip=teacher.address_zip,
        latitude=latitude,
        longitude=longitude
    )
    
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    
    return db_teacher

@router.get("/", response_model=List[TeacherListItem])
def get_teachers(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    search: Optional[str] = None,
    subject: Optional[str] = None,
    city: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Teacher)
    
    # Apply filters
    if search:
        query = query.filter(Teacher.full_name.ilike(f"%{search}%"))
    if subject:
        query = query.filter(Teacher.subjects.ilike(f"%{subject}%"))
    if city:
        query = query.filter(Teacher.address_city.ilike(f"%{city}%"))
    
    teachers = query.offset(skip).limit(limit).all()
    return teachers

@router.get("/{teacher_id}", response_model=TeacherResponse)
def get_teacher(teacher_id: int, db: Session = Depends(get_db)):
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher
