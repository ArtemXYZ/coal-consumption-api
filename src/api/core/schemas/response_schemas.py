"""
    Модуль содержит схемы валидации (PYDANTIC).
    Response Schemas (для исходящих данных).
"""

from pydantic import BaseModel, Field


# ======================================================================================================================
class ProductCoalFederalResponseBase(BaseModel):
    """
        Схема ответа с данными о расходе угля за указанный месяц.
    """

    expense_coal: float | int = Field(..., description="Объем потребления")
    abbreviation: str = Field(..., description="Аббревиатура Федерального округа")
    district_name_ru: str = Field(..., description="Федеральный округ")
    # year_month: str = Field(..., description="Значение среза по году и месяцу")
    # federal_district: str = Field(..., description="Федеральный округ")


class ProductCoalFederalResponseMonth(BaseModel):
    """
        Схема ответа с данными о расходе угля за указанный месяц.
    """

    # success: bool = Field(..., description="Значение успеха выполнения запроса."),
    date_query: str = Field(..., description="Год и месяц среза в запросе.")
    data: list[ProductCoalFederalResponseBase] = Field(..., description="Основные данные по запросу.")


class ProductCoalFederalResponsePeriod(BaseModel):
    """
        Схема ответа с данными о расходе угля за указанный период (по ФО).
    """

    date_query: dict = Field(..., description="Начальная и конечная даты среза в запросе. Конечная дата опциональная.")
    data: list[ProductCoalFederalResponseBase] = Field(..., description="Основные данные по запросу.")


class ProductCoalCountryResponsePeriod(BaseModel):
    """
        Схема ответа с данными о расходе угля за указанный период (по России).
    """

    date_query: dict = Field(..., description="Начальная и конечная даты среза в запросе. Конечная дата опциональная.")
    expense_coal: float | int = Field(..., description="Объем потребления")


class ProductCoalCountryResponseMonth(BaseModel):
    """
        Схема ответа с данными о расходе угля за указанный период (по России).
    """

    date_query: str = Field(..., description="Год и месяц среза в запросе.")
    expense_coal: float | int = Field(..., description="Объем потребления")
