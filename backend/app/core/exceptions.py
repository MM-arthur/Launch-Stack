from fastapi import HTTPException, status


class AppException(Exception):
    def __init__(self, code: int = 400, message: str = "请求错误", data: dict = None):
        self.code = code
        self.message = message
        self.data = data or {}


class UnauthorizedException(AppException):
    def __init__(self, message: str = "未授权"):
        super().__init__(code=401, message=message)


class ForbiddenException(AppException):
    def __init__(self, message: str = "无权限"):
        super().__init__(code=403, message=message)


class NotFoundException(AppException):
    def __init__(self, message: str = "资源不存在"):
        super().__init__(code=404, message=message)


class BadRequestException(AppException):
    def __init__(self, message: str = "请求参数错误"):
        super().__init__(code=400, message=message)


def raise_not_found(message: str = "资源不存在"):
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"code": 404, "message": message}
    )


def raise_unauthorized(message: str = "未授权"):
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail={"code": 401, "message": message}
    )


def raise_forbidden(message: str = "无权限"):
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail={"code": 403, "message": message}
    )


def raise_bad_request(message: str = "请求参数错误"):
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail={"code": 400, "message": message}
    )
