from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.infrastructure.database import get_db
from app.services.user_service import UserService
from app.schemas.schemas import UserCreate, UserUpdate, UserResponse
from app.utils.response import api_response

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    data, error, status = UserService(db).create_user(user)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="User created successfully", data=UserResponse.model_validate(data).model_dump(), status_code=status)

@router.get("/")
def list_users(db: Session = Depends(get_db)):
    data, _, status = UserService(db).list_users()
    users_list = [UserResponse.model_validate(u).model_dump() for u in data]
    return api_response(success=True, message="Users retrieved", data=users_list, status_code=status)

@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    data, error, status = UserService(db).get_user(user_id)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="User retrieved", data=UserResponse.model_validate(data).model_dump(), status_code=status)

@router.put("/{user_id}")
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    data, error, status = UserService(db).update_user(user_id, user)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="User updated successfully", data=UserResponse.model_validate(data).model_dump(), status_code=status)

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    _, error, status = UserService(db).delete_user(user_id)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="User deleted successfully", status_code=status)

# Rota para a Consulta Relacional
@router.get("/{user_id}/courses")
def get_user_courses(user_id: int, db: Session = Depends(get_db)):
    data, error, status = UserService(db).get_user_courses(user_id)
    if error:
        return api_response(success=False, message=error, status_code=status)
    return api_response(success=True, message="User courses retrieved", data=data, status_code=status)