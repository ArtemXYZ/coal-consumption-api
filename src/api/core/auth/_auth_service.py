# # app/api/v1/endpoints/auth.py
# from fastapi import APIRouter, Depends, HTTPException
# from fastapi.security import OAuth2PasswordRequestForm
# from app.schemas.user import UserCreate, Token
# from app.services.auth_service import AuthService
# from app.core.security import get_current_user
#
# router = APIRouter(prefix="/auth", tags=["auth"])
#
# @router.post("/login", response_model=Token)
# async def login(
#     form_data: OAuth2PasswordRequestForm = Depends(),
#     auth_service: AuthService = Depends()
# ):
#     """Авторизация пользователя (получение JWT токена)"""
#     return auth_service.authenticate_user(form_data.username, form_data.password)
#
# @router.post("/register", response_model=Token)
# async def register(
#     user_data: UserCreate,
#     auth_service: AuthService = Depends()
# ):
#     """Регистрация нового пользователя"""
#     return auth_service.register_new_user(user_data)