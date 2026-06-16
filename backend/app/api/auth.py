from http.client import HTTPException

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status

from app.database import get_db
from app.schemas.auth import UserResponse, RegisterRequest, TokenResponse, LoginRequest, RefreshRequest
from app.schemas.response import ApiResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["认证"])

def get_auth_service(db: AsyncSession = Depends(get_db)) -> AuthService:
    return AuthService(db)

@router.post("/register", response_model=ApiResponse[UserResponse], status_code=status.HTTP_201_CREATED)
async def register(
        req: RegisterRequest,
        auth_service: AuthService = Depends(get_auth_service)
):
        user = await auth_service.register(
            req.username,
            req.email,
            req.password,
            req.role
        )
        return ApiResponse.success(user, "注册成功")

@router.post("/login", response_model=ApiResponse[TokenResponse])
async def login(
        req: LoginRequest,
        auth_service: AuthService = Depends(get_auth_service)
):
    token = await auth_service.login(req.username, req.password)
    return ApiResponse.success(token, "登录成功")

@router.post("/refresh", response_model=ApiResponse[TokenResponse])
async def refresh(req: RefreshRequest):
    service = AuthService(None)
    token = await service.refresh_access_token(req.refresh_token)
    return ApiResponse.success(token, "刷新成功")