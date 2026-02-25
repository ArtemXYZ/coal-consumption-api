"""
    Модуль содержит endpoints:

        1 значение на выходе:
            - Расход угля по России на дату (период).
            - Расход угля по России с начала года.
            - Расход угля по России за месяц.
"""

from typing import Annotated
from fastapi import APIRouter, Depends, Query, Path, HTTPException, status

from sqlalchemy.ext.asyncio import AsyncSession
from starlette.requests import Request

from src.api.core.db.db_clients.init_db_client import db_client
from src.api.core.exceptions.exceptions import (
    NoFoundCoalExpenseMonthError,
    NoFoundCoalExpensePeriodError,
    InvalidDateError,
    InvalidPeriodError,
    NoFoundCoalExpenseBeginningYearError
)
from src.api.core.safety.rate_limiter import limiter
from src.api.core.schemas.response_schemas import ProductCoalCountryResponsePeriod, ProductCoalCountryResponseMonth

from src.api.core.services.crud_product_data import CRUDCoalProductData

router = APIRouter(tags=["Country 🇷🇺"])


# ======================================================================================================================
@limiter.limit('1 per second')  # 1 per second
@router.get(
    "/period",
    response_model=ProductCoalCountryResponsePeriod,
    summary="Расход угля по России за период.",
    description="Возвращает данные о потреблении угля по России за указанный период."
)
async def get_expense_coal_country_by_period(
        request: Request,  # Для лимитора
        # -----------------------------------------------------------------------------
        start: Annotated[
            str,
            Query(
                title='Начальная дата среза (или срез по дате).',
                pattern='^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$',
                description="Срез по дате или начальная дата среза в формате YYYY-MM-DD, "
                            "если указан второй параметр конечной даты."
            )
        ],
        end: Annotated[
            str,
            Query(
                title='Конечная дата среза (опционально).',
                pattern='^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$',
                description="Конечная дата среза в формате YYYY-MM-DD. (опционально)."
            )
        ] = None,
        # -----------------------------------------------------------------------------
        session: AsyncSession = Depends(db_client.scoped_session_dependency),
):
    """
        Расход угля по России на дату (период).
        Срез выполняется по дате или начальная дата среза в формате YYYY-MM-DD,
        если указан второй параметр конечной даты.

        :param request:
        :param start: Начальная дата среза.
        :param end: Конечная дата среза.
        :param session: Сессия БД
        :return: Расход угля по Федеральным Округам за период.
    """

    coal_service = CRUDCoalProductData(session)

    try:

        return await coal_service.get_expense_coal_country_period(start, end)

    except InvalidDateError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            # "Некорректный формат даты. Используйте YYYY-MM-DD"
            detail=str(error)
        )

    except InvalidPeriodError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            # "Конечная дата не может быть раньше начальной"
            detail=str(error)
        )

    except NoFoundCoalExpensePeriodError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@limiter.limit("1/second")  # 1 per second
@router.get(
    "/month/{year}/{month}",
    response_model=ProductCoalCountryResponseMonth,
    summary="Расход угля по России за указанный месяц.",
    description="Возвращает данные о потреблении угля по России за указанный месяц."
)
async def get_expense_coal_country_by_month(
        request: Request,  # Для лимитора
        # -----------------------------------------------------------------------------
        year: Annotated[int, Path(title='Год', ge=2000, le=2100, description="Год в формате YYYY")],
        month: Annotated[int, Path(title='Месяц', ge=1, le=12, description="Месяц (1-12)")],

        # -----------------------------------------------------------------------------
        session: AsyncSession = Depends(db_client.scoped_session_dependency),
):
    """
        Расход угля по России за месяц.

        :param request:
        :param year: Год, параметр среза.
        :param month: Месяц, параметр среза.
        :param session: Сессия БД
        :return: Расход угля по России за указанный месяц.
    """

    coal_service = CRUDCoalProductData(session)

    try:
        return await coal_service.get_expense_coal_country_month(year, month)
    except NoFoundCoalExpenseMonthError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))


@limiter.limit("1/second")  # 1 per second
@router.get(
    "/begin-year/{year}",
    response_model=ProductCoalCountryResponseMonth,
    summary="Расход угля по России с начала указанного года.",
    description="Возвращает данные о потреблении угля по России с начала указанного года."
)
async def expense_coal_country_by_since_beginning_year(
        request: Request,  # Для лимитора
        # -----------------------------------------------------------------------------
        year: Annotated[int, Path(title='Год', ge=2000, le=2100, description="Год в формате YYYY")],
        # -----------------------------------------------------------------------------
        session: AsyncSession = Depends(db_client.scoped_session_dependency),
):
    """
         Расход угля по России с начала года.

        :param request:
        :param year: Год, параметр среза.
        :param session: Сессия БД
        :return: Расход угля по России с начала указанного года..
    """

    coal_service = CRUDCoalProductData(session)

    try:
        return await coal_service.get_expense_coal_country_begin_year(year)
    except NoFoundCoalExpenseBeginningYearError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))
