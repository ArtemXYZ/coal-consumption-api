"""
    Модуль содержит инициализацию приложения и подключение роутеров.
    Минималистичный состав.
"""

import uvicorn
from fastapi import FastAPI

# from starlette.middleware import Middleware

# Лимитер запросов:
from src.api.core.safety.rate_limiter import limiter
from src.api.core.exceptions.exceptions import get_rate_limit_exceeded_handler
#
# from src.api.core.middlewares.middleware import DBSessionMiddleware, CheckIpMiddleware
from src.api.settings.config import settings
# Импорт модулей с роутерами:
from src.api.endpoints.one_output_value import consumption_coal_by_country
from src.api.endpoints.eight_output_value import consumption_coal_by_federal_district

from slowapi.errors import RateLimitExceeded

# ======================================================================================================================
app = FastAPI(
    debug=True,
    title="Coal Data API",
    version="1.0.0",
    description='Coal Data API',
    # middleware=[Middleware(DBSessionMiddleware), Middleware(CheckIpMiddleware)]
)

# ------------------------------------ Подключение "Лимитера запросов (защита от DDoS-атаки)":
app.limiter = limiter

# ------------------------------------ Подключение Middleware:
# app.add_middleware(DBSessionMiddleware)
# app.add_middleware(CheckIpMiddleware)

# ------------------------------------ Подключение роутеров:
app.include_router(consumption_coal_by_country.router, prefix=settings.api_prefix_country)
app.include_router(consumption_coal_by_federal_district.router, prefix=settings.api_prefix_federal)

# ------------------------------------ Регистрируем обработчики ошибок:
app.exception_handler(RateLimitExceeded)(get_rate_limit_exceeded_handler)  # Лимитер запросов.

# ======================================================================================================================
if __name__ == "__main__":
    uvicorn.run("src.run_app:app", port=8005, reload=True)




