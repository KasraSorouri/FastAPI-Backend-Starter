from fastapi import HTTPException, status

from app.core.security import verify_password, create_access_token
from app.schemas.tokens import Token
from app.services.users import UserService

# Authenticate Password
async def authenticate_user(username: str, password: str):
    user = await UserService.get_user_by_username(username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

# Login and get Token
async def login_for_access_token(username: str, password: str) -> Token:
    # Authenticate User
    if not username or not password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username and password are required",
        )
    user = await authenticate_user(username, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Make Token
    access_token = create_access_token(data={"sub": user.username})
    return Token(access_token=access_token, token_type="bearer")