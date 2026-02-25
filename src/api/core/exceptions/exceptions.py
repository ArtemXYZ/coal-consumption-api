"""
    Модуль содержит классы кастомных ошибок.
"""

from slowapi.errors import RateLimitExceeded
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.status import HTTP_429_TOO_MANY_REQUESTS


# from fastapi import HTTPException, status
# from fastapi.exceptions import RequestValidationError
# from starlette.exceptions import HTTPException as StarletteHTTPException


# ======================================================================================================================
async def get_rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
    """
        Обработчик ошибок превышения лимита.
        # @app.exception_handler(RateLimitExceeded)  # Вариант подключения (здесь дает циклическую ошибку).
        :param request:
        :param exc:
        :return:
    """

    return JSONResponse(
        status_code=HTTP_429_TOO_MANY_REQUESTS,
        content={
            # "detail": "Too many requests. Please try again later."
            "detail": "Слишком много запросов. Пожалуйста, попробуйте позже.",
            "retry_after": f"{exc.detail} секунд"  # Время до следующего запроса
        },
        headers={"Retry-After": str(exc.detail)}
    )


class NoFoundCoalExpenseBeginningYearError(Exception):
    """
        '❌ Error: data on coal consumption at the beginning of the year were not found'
    """
    pass


class NoFoundCoalExpenseMonthError(Exception):
    """
        '❌ Error: No coal consumption data found for the month'
    """
    pass


class NoFoundCoalExpensePeriodError(Exception):
    """
        '❌ Error: data on coal consumption for the period was not found'
    """
    pass


class InvalidPeriodError(Exception):
    """
        '❌ Error: the end date cannot be earlier than the start date'
    """
    pass


class InvalidDateError(Exception):
    """
        '❌ Error: incorrect date'
    """
    pass

# =======================================
# class BaseAPIException(HTTPException):
#     def __init__(self, status_code: int, detail: str = None):
#         super().__init__(status_code=status_code, detail=detail)
#
#
# class NotFoundException(BaseAPIException):
#     def __init__(self, detail: str = "Resource not found"):
#         super().__init__(status_code=status.HTTP_404_NOT_FOUND, detail=detail)
#
#
# async def http_exception_handler(request, exc):
#     return JSONResponse(
#         status_code=exc.status_code,
#         content={"detail": exc.detail},
#     )
#
#
# async def validation_exception_handler(request, exc):
#     return JSONResponse(
#         status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
#         content={"detail": exc.errors()},
#     )
#
#
# exception_handlers = {
#     HTTPException: http_exception_handler,
#     RequestValidationError: validation_exception_handler,
#     StarletteHTTPException: http_exception_handler,
# }
