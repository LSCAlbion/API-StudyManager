from app.repositories.custom_repositories import CourseRepository
from app.schemas.schemas import CourseCreate, CourseUpdate

class CourseService:
    def __init__(self, db):
        self.repo = CourseRepository(db)

    def create_course(self, data: CourseCreate):
        course = self.repo.create(data.model_dump())
        return course, None, 201

    def list_courses(self):
        return self.repo.get_all(), None, 200

    def get_course(self, course_id: int):
        course = self.repo.get_by_id(course_id)
        if not course:
            return None, "Course not found", 404
        return course, None, 200

    def update_course(self, course_id: int, data: CourseUpdate):
        course = self.repo.get_by_id(course_id)
        if not course:
            return None, "Course not found", 404

        update_data = data.model_dump(exclude_unset=True)
        updated_course = self.repo.update(course, update_data)
        return updated_course, None, 200

    def delete_course(self, course_id: int):
        course = self.repo.get_by_id(course_id)
        if not course:
            return False, "Course not found", 404
            
        self.repo.delete(course)
        return True, None, 200
    