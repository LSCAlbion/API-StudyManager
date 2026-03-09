from app.repositories.custom_repositories import EnrollmentRepository, UserRepository, CourseRepository
from app.schemas.schemas import EnrollmentCreate

class EnrollmentService:
    def __init__(self, db):
        self.repo = EnrollmentRepository(db)
        self.user_repo = UserRepository(db)
        self.course_repo = CourseRepository(db)

    def create_enrollment(self, data: EnrollmentCreate):
        if not self.user_repo.get_by_id(data.user_id):
            return None, "User not found", 404

        if not self.course_repo.get_by_id(data.course_id):
            return None, "Course not found", 404

        if self.repo.check_duplicate(data.user_id, data.course_id):
            return None, "User is already enrolled in this course", 400

        enrollment = self.repo.create(data.model_dump())
        return enrollment, None, 201