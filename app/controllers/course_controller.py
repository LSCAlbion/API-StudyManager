from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.infrastructure.database import get_db
from app.services.course_service import CourseService
from app.schemas.schemas import CourseCreate, CourseUpdate, CourseResponse
from app.utils.response import api_response

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/")
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    data, error, status = CourseService(db).create_course(course)
    return api_response(success=True, message="Course created", data=CourseResponse.model_validate(data).model_dump(), status_code=status)

@router.get("/")
def list_courses(db: Session = Depends(get_db)):
    data, _, status = CourseService(db).list_courses()
    courses_list = [CourseResponse.model_validate(c).model_dump() for c in data]
    return api_response(success=True, message="Courses retrieved", data=courses_list, status_code=status)

@router.get("/{course_id}")
def get_course(course_id: int, db: Session = Depends(get_db)):
    data, error, status = CourseService(db).get_course(course_id)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="Course retrieved", data=CourseResponse.model_validate(data).model_dump(), status_code=status)

@router.put("/{course_id}")
def update_course(course_id: int, course: CourseUpdate, db: Session = Depends(get_db)):
    data, error, status = CourseService(db).update_course(course_id, course)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="Course updated", data=CourseResponse.model_validate(data).model_dump(), status_code=status)

@router.delete("/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    _, error, status = CourseService(db).delete_course(course_id)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="Course deleted", status_code=status)