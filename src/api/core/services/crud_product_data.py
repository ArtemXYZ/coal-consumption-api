"""
    Модуль содержит логик получения и обработки данных о продукте.
    CRUDProductData
"""

from datetime import datetime

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

# from src.api.core.db.db_clients.init_db_client import db_client
from src.api.core.db.storage.sql import *
from src.api.core.exceptions.exceptions import (
    NoFoundCoalExpenseMonthError,
    NoFoundCoalExpensePeriodError,
    InvalidPeriodError,
    InvalidDateError,
    NoFoundCoalExpenseBeginningYearError
)


# ======================================================================================================================
class CRUDCoalProductData:
    """
        Класс содержит методы обработки данных по потребляемому углю из базы данных.
        Ошибка "Не найдено данных по расходу угля за месяц".
    """

    def __init__(
            self
            , session: AsyncSession
    ):  #
        self.session = session
        # self.session: AsyncSession = db_client.session_dependency() # Так не работает.

    async def get_expense_coal_federal_district_month(self, year: int, month: int) -> dict:
        """
            Получение данных о расходе угля. Запрос в бд.
            :return:
        """

        date_query: str = f"{year}-{month:02d}"

        result_tmp = await self.session.execute(
            text(GET_COAL_CONSUMPTION_BY_FEDERAL_DISTRICT_PER_MONTH),
            {"year": year, "month": month}
        )

        result = [
            {
                "expense_coal": row[0],
                "abbreviation": row[1],
                "district_name_ru": row[2],
                # "year_month": row[3]
            }
            for row in result_tmp.fetchall()  # Обрабатываем все строки
        ]

        if not result:
            raise NoFoundCoalExpenseMonthError('❌ Error: No coal consumption data found for the month')

        return {
            'date_query': date_query,
            'data': result
        }

    async def get_expense_coal_federal_district_period(self, start: str, end: str | None) -> dict:
        """
            Получение данных о расходе угля. Запрос в бд.
            Срез выполняется по дате или начальная дата среза в формате YYYY-MM-DD,
            если указан второй параметр конечной даты.

            :param start: Начальная дата среза.
            :param end: Конечная дата среза.
            :return:
        """

        try:
            # Валидация дат
            start_date = datetime.strptime(start, "%Y-%m-%d").date()
            end_date = datetime.strptime(end, "%Y-%m-%d").date() if end else None
        except ValueError as e:
            raise InvalidDateError('❌ Error: incorrect date')

        if end_date and end_date < start_date:
            raise InvalidPeriodError(
                '❌ Error: the end date cannot be earlier than the start date.'
            )

        result_tmp = await self.session.execute(
            text(
                GET_COAL_CONSUMPTION_BY_FEDERAL_DISTRICT_PER_PERIOD
            ),
            # Для фильтрации по дате - передаем в запрос ту же дату для конечного значения среза.
            {"start": start_date, "end": start_date if end_date is None else end_date}
        )

        result = [
            {
                "expense_coal": row[0],
                "abbreviation": row[1],
                "district_name_ru": row[2],
            }
            for row in result_tmp.fetchall()  # Обрабатываем все строки
        ]

        if not result:
            raise NoFoundCoalExpensePeriodError('❌ Error: data on coal consumption for the period was not found')

        return {
            'date_query': {"start": start, "end": end},
            'data': result
        }

    # -----------------------------------------------------

    async def get_expense_coal_country_period(self, start: str, end: str | None) -> dict:
        """
            Получение данных о расходе угля по России. Запрос в бд. Одно значение на выходе.
            Срез выполняется по дате или начальная дата среза в формате YYYY-MM-DD,
            если указан второй параметр конечной даты.

            :param start: Начальная дата среза.
            :param end: Конечная дата среза.
            :return:
        """

        try:
            # Валидация дат
            start_date = datetime.strptime(start, "%Y-%m-%d").date()
            end_date = datetime.strptime(end, "%Y-%m-%d").date() if end else None
        except ValueError as e:
            raise InvalidDateError('❌ Error: incorrect date')

        if end_date and end_date < start_date:
            raise InvalidPeriodError(
                '❌ Error: the end date cannot be earlier than the start date.'
            )

        result_tmp = await self.session.execute(
            text(
                GET_COAL_CONSUMPTION_BY_COUNTRY_PER_PERIOD
            ),
            # Для фильтрации по дате - передаем в запрос ту же дату для конечного значения среза.
            {"start": start_date, "end": start_date if end_date is None else end_date}
        )

        result = [row for row in result_tmp.fetchall()]

        if not result[0][0]:
            raise NoFoundCoalExpensePeriodError('❌ Error: data on coal consumption for the period was not found')

        return {
            'date_query': {"start": start, "end": end},
            'expense_coal': float(result[0][0])
        }

    async def get_expense_coal_country_month(self, year: int, month: int) -> dict:
        """
            Получение данных о расходе угля. Запрос в бд.
            :return:
        """

        date_query: str = f"{year}-{month:02d}"

        result_tmp = await self.session.execute(
            text(GET_COAL_CONSUMPTION_BY_COUNTRY_PER_MONTH),
            {"year": year, "month": month}
        )

        result = [row for row in result_tmp.fetchall()]

        # print(result) [(None,)]
        if not result[0][0]:
            raise NoFoundCoalExpenseMonthError('❌ Error: No coal consumption data found for the month')

        return {
            'date_query': date_query,
            'expense_coal': float(result[0][0])
        }

    # -------------------------
    async def get_expense_coal_country_begin_year(self, year: int) -> dict:
        """
            Получение данных о расходе угля. Запрос в бд.
            :return:
        """

        result_tmp = await self.session.execute(
            text(GET_COAL_CONSUMPTION_BY_COUNTRY_PER_BEGIN_YEAR),
            {"year": year}
        )

        result = [row for row in result_tmp.fetchall()]

        # print(result) [(None,)]
        if not result[0][0]:
            raise NoFoundCoalExpenseBeginningYearError(
                '❌ Error: data on coal consumption at the beginning of the year were not found'
            )

        return {
            'date_query': f"{year}",
            'expense_coal': float(result[0][0])
        }
