# # """
# #     Модуль содержит методы     .
# # """
# #
# # from sqlalchemy.ext.asyncio import AsyncSession
# #
# # from src.api.schemas.response_schemas import MonthlyCoalFederalDistrictResponse
# #
# #
# # # Зависимость
# # async def get_coal_month(session: AsyncSession, month) -> MonthlyCoalFederalDistrictResponse:
# #     return CoalRepository(session)
#
#
# from fastapi import Depends
# from sqlalchemy.ext.asyncio import AsyncSession
#
# from src.api.db.session import db_client
# from src.api.core._rate_limiter import RateLimiter
#
#
# def get_db_session() -> AsyncSession:
#     return Depends(db_client.session_dependency)
#
#
# def get_rate_limiter() -> RateLimiter:
#     return Depends(RateLimiter)
