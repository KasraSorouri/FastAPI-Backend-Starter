from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from app.services.auth import login_for_access_token
from app.schemas.tokens import Token

router = APIRouter()

@router.post("/auth")
async def authenticate(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]) -> Token:
    token = await login_for_access_token(form_data.username, form_data.password)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token
