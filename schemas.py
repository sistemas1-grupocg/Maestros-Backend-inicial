from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class TeacherBase(BaseModel):
    full_name: str
    email: EmailStr
    phone_number: str
    subjects: str
    years_experience: int
    address_street: str
    address_city: str
    address_state: str
    address_country: str
    address_zip: str

class TeacherCreate(TeacherBase):
    password: str

class TeacherResponse(TeacherBase):
    id: int
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    created_at: datetime

    class Config:
        from_attributes = True

class TeacherLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TeacherListItem(BaseModel):
    id: int
    full_name: str
    subjects: str
    address_city: str
    address_country: str
    years_experience: int

    class Config:
        from_attributes = True
