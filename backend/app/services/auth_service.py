import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories import UserRepository
from app.schemas.response import ConflictException, UnauthorizedException
from app.util.security import hash_password, verify_password, create_access_token, create_refresh_token, decode_token
from app.schemas.auth import RegisterRequest, TokenResponse, UserResponse, LoginRequest

class AuthService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(db)

    async def register(self, username: str, email: str, password: str, role: str) -> UserResponse:
        if await self.user_repo.username_exists(username):
            raise ConflictException("用户名已存在")
        if await self.user_repo.email_exists(email):
            raise ConflictException("邮箱已存在")
        user = User(
            username=username,
            email=email,
            password_hash=hash_password(password),
            role=role
        )
        user = await self.user_repo.create(user)
        await self.db.commit()
        await self.db.refresh(user)
        return UserResponse.model_validate(user)

    async def login(self, username: str, password: str) -> TokenResponse:
        user = await self.user_repo.get_by_username(username)
        if not user or not verify_password(password, user.password_hash):
            raise UnauthorizedException("用户名或密码错误")
        subject = str(user.id)
        return TokenResponse(
            access_token=create_access_token(subject),
            refresh_token=create_refresh_token(subject)
        )

    async def refresh_access_token(self, refresh_token: str) -> TokenResponse:
        payload = decode_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise UnauthorizedException("无效的刷新令牌")
        user_id = payload.get("sub")
        return TokenResponse(
            access_token=create_access_token(user_id),
            refresh_token=create_refresh_token(user_id)
        )
