from app.repositories.custom_repositories import UserRepository
from app.schemas.schemas import UserCreate, UserUpdate

class UserService:
    def __init__(self, db):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate):
        if self.repo.get_by_email(data.email):
            return None, "Email already exists", 400
        
        user = self.repo.create(data.model_dump())
        return user, None, 201

    def list_users(self):
        users = self.repo.get_all()
        return users, None, 200

    def get_user(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            return None, "User not found", 404
        return user, None, 200

    def update_user(self, user_id: int, data: UserUpdate):
        user = self.repo.get_by_id(user_id)
        if not user:
            return None, "User not found", 404

        update_data = data.model_dump(exclude_unset=True)
        
        if "email" in update_data and update_data["email"] != user.email:
            if self.repo.get_by_email(update_data["email"]):
                return None, "Email already in use", 400

        updated_user = self.repo.update(user, update_data)
        return updated_user, None, 200

    def delete_user(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            return False, "User not found", 404
            
        self.repo.delete(user)
        return True, None, 200

    def get_user_courses(self, user_id: int):
        user = self.repo.get_by_id(user_id)
        if not user:
            return None, "User not found", 404

        courses = [enrollment.course for enrollment in user.enrollments]
        
        user_data = {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "created_at": user.created_at.isoformat(),
            "courses": [{"id": c.id, "title": c.title, "description": c.description, "workload": c.workload} for c in courses]
        }
        return user_data, None, 200