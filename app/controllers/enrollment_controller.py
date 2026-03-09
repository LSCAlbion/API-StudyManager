from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.infrastructure.database import get_db
from app.services.enrollment_service import EnrollmentService
from app.schemas.schemas import EnrollmentCreate
from app.utils.response import api_response

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/")
def create_enrollment(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    data, error, status = EnrollmentService(db).create_enrollment(enrollment)
    if error:
        return api_response(success=False, message=error, status_code=status)
    
    response_data = {"id": data.id, "user_id": data.user_id, "course_id": data.course_id}
    return api_response(success=True, message="Enrollment created successfully", data=response_data, status_code=status)