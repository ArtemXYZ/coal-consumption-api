"""
    Модуль содержит кастомный класс обеспечивающий подключение к бд асинхронно.
"""

from asyncio import current_task
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
    async_scoped_session,
)


# ======================================================================================================================
class AsyncDbClient:  # SessionMaker
    """
            Реализация клиента базы данных, единой точки обработки подключений.

            :param url: DSN-строка подключения к БД
            :type url: str
            :param echo: Флаг логирования SQL-запросов, defaults to False
            :type echo: bool, optional
    """

    def __init__(self, url: str, echo: bool = False):
        self.engine = create_async_engine(url=url, echo=echo)
        self.session_factory = async_sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    def get_scoped_session(self):
        """
            Создает scoped-сессию, привязанную к текущей асинхронной задаче.

            :return: Сессия с областью видимости
            :rtype: async_scoped_session
        """

        session = async_scoped_session(
            session_factory=self.session_factory,
            scopefunc=current_task,
        )
        return session

    async def session_dependency(self) -> AsyncSession:
        """
            Генератор зависимостей для FastAPI с обычной сессией.

            :return: Асинхронная сессия БД
            :rtype: AsyncSession
            :yield: Сессия БД
        """

        async with self.session_factory() as session:
            try:
                yield session
            finally:
                await session.close()  # Гарантированное закрытие

    async def scoped_session_dependency(self) -> AsyncSession:
        """
            Генератор зависимостей для FastAPI с scoped-сессией.

            :return: Scoped-сессия БД
            :rtype: AsyncSession
            :yield: Сессия с областью видимости
        """

        session = self.get_scoped_session()
        try:
            yield session
        finally:
            await session.remove()  # Важно для scoped-сессий

# ======================================================================================================================
