"""
    Модуль содержит схемы валидации (PYDANTIC).
    Request Schemas (для входящих параметров).
"""

# from typing import TYPE_CHECKING
from pydantic import BaseModel, Field
# from datetime import date


# ======================================================================================================================
class MonthPathParam(BaseModel):
    """
        Валидация path-параметра запроса месяца для "expense_coal_federal_district_by_month"
    """

    year: int = Field(
        ...,
        ge=2000,
        le=2100,
        description="Год в формате YYYY",
    )
    month: int = Field(
        ...,
        ge=1,
        le=12,
        description="Параметр запроса: фильтр по месяцу. Месяц в формате MM",
    )
