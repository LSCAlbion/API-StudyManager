from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# --- USER SCHEMAS ---
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None

class UserResponse(UserBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

# --- COURSE SCHEMAS ---
class CourseBase(BaseModel):
    title: str
    description: Optional[str] = None
    workload: int

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    workload: Optional[int] = None

class CourseResponse(CourseBase):
    id: int
    class Config:
        from_attributes = True

# --- ENROLLMENT SCHEMAS ---
class EnrollmentCreate(BaseModel):
    user_id: int
    course_id: int

class UserCoursesResponse(UserResponse):
    courses: List[CourseResponse] = []