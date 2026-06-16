from typing import TypeVar, Generic, Optional

from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from starlette.responses import JSONResponse

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    code: int = 200
    message: str = "success"
    data: Optional[T] = None

    @classmethod
    def success(cls, data: T = None, message: str = "success"):
        return cls(code=200, message=message, data=data)

class BusinessException(Exception):
    def __init__(self, code: int = 400, message: str = "操作失败"):
        self.code = code
        self.message = message

class NotFoundException(BusinessException):
    def __init__(self, message: str = "未找到资源"):
        super().__init__(code=404, message=message)

class UnauthorizedException(BusinessException):
    def __init__(self, message: str = "未授权"):
        super().__init__(code=401, message=message)

class ForbiddenException(BusinessException):
    def __init__(self, message: str = "无权限"):
        super().__init__(code=403, message=message)

class ConflictException(BusinessException):
    def __init__(self, message: str = "资源冲突"):
        super().__init__(code=409, message=message)

def register_exception_handlers(app: FastAPI) -> None:

    @app.exception_handler(BusinessException)
    async def business_exception_handler(request: Request, exc: BusinessException):
        return JSONResponse(
            status_code=200,
            content=ApiResponse(code=exc.code, message=exc.message, data=None).model_dump()
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        return JSONResponse(
            status_code=200,
            content=ApiResponse(
                code=exc.status_code,
                message=str(exc.detail),
                data=None
            ).model_dump()
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=200,
            content=ApiResponse(
                code=500,
                message="服务器内部错误",
                data=None
            ).model_dump()
        )