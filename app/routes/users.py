from fastapi import APIRouter, Depends,HTTPException, Path
from sqlmodel import Session
from typing import Annotated

from app.models.user import User
from app.schemas.users import NewUser, UserUpdate, UserOut
from app.services.users import UserService
from app.core.dependencies import get_current_user


router = APIRouter()

@router.post("/", response_model = UserOut)
async def create_user(user_data: NewUser):
    try:
        user = await UserService.create_user(user_data)
        user_out = UserOut.model_validate(user, from_attributes=True)
        return user_out
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create user: {str(e)}") from e

@router.get("/{user_id}", response_model = UserOut)
async def read_user(user_id: Annotated[int, Path(title="The ID of the user to get")]):
    print(f' ****** type user id -> {type(user_id)} **** {user_id}')
    user = await UserService.get_user_by_id(int(user_id))
    return user


@router.put("/{user_id}", response_model = UserOut)
async def update_user(user_id: int, user_data: UserUpdate, current_user: User = Depends(get_current_user)):
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this user")
    user = await UserService.update_user(user_id, user_data)
    return user
