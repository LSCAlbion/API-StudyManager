from app.repositories.base_repository import BaseRepository
from app.entities.models import User, Course, Enrollment

class UserRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(db, User)

    def get_by_email(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

class CourseRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(db, Course)

class EnrollmentRepository(BaseRepository):
    def __init__(self, db):
        super().__init__(db, Enrollment)

    def check_duplicate(self, user_id: int, course_id: int):
        return self.db.query(Enrollment).filter(
            Enrollment.user_id == user_id, 
            Enrollment.course_id == course_id
        ).first()