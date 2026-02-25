"""
    Модуль содержит инициализацию асинхронной сессии с базой данной через кастомный класс-класс-клиент.
"""

from src.api.settings.config import settings

from src.api.core.db.db_clients.async_db_client import AsyncDbClient

# ======================================================================================================================
db_client = AsyncDbClient(
    url=settings.ds_project_db.url,
    echo=settings.ds_project_db.echo,
)
# session = db_client.scoped_session_dependency
# ======================================================================================================================
# print(settings.model_dump()) Тест конфига.
