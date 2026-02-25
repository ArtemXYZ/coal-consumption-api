"""
    Модуль содержит endpoints:

        8 значений на выходе:
            - Расход угля по ФО на дату (период).
            - Расход угля по ФО за месяц.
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
    InvalidPeriodError
)
from src.api.core.safety.rate_limiter import limiter
from src.api.core.schemas.response_schemas import ProductCoalFederalResponseMonth, ProductCoalFederalResponsePeriod

from src.api.core.services.crud_product_data import CRUDCoalProductData

# from src.api.core.services.init_service import coal_service

router = APIRouter(tags=["Federal 🏙"])  # 🧩


# ======================================================================================================================
@limiter.limit("1/second")  # 1 per second
@router.get(
    "/month/{year}/{month}",
    response_model=ProductCoalFederalResponseMonth,
    summary="Расход угля по Федеральным Округам за указанный месяц.",
    description="Возвращает данные о потреблении угля по федеральным округам за указанный месяц."
)
async def get_expense_coal_federal_district_by_month(
        request: Request,  # Для лимитора
        # -----------------------------------------------------------------------------
        year: Annotated[int, Path(title='', ge=2000, le=2100, description="Год в формате YYYY")],
        month: Annotated[int, Path(ge=1, le=12, description="Месяц (1-12)")],
        # -----------------------------------------------------------------------------
        session: AsyncSession = Depends(db_client.scoped_session_dependency),
):
    """
        Расход угля по ФО за месяц.

        :param request:
        :param year: Год, параметр среза.
        :param month: Месяц, параметр среза.
        :param session: Сессия БД
        :return: Расход угля по Федеральным Округам за указанный месяц.
    """

    coal_service = CRUDCoalProductData(session)

    try:
        # result = await coal_service.get_district_expense_coal_month(year, month)
        return await coal_service.get_expense_coal_federal_district_month(year, month)
    except NoFoundCoalExpenseMonthError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error))


@limiter.limit('1 per second')  # 1 per second
@router.get(
    "/period",
    response_model=ProductCoalFederalResponsePeriod,
    summary="Расход угля по Федеральным Округам за период.",
    description="Возвращает данные о потреблении угля по федеральным округам за указанный период."
)
async def get_expense_coal_federal_district_by_period(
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
        Расход угля по ФО на дату (период).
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

        return await coal_service.get_expense_coal_federal_district_period(start, end)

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
