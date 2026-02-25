# """
#     Модуль содержит реализации промежуточных слоев приложения.
#
#     Справочно:
#
#         Для реализации Middleware есть 2 способа: 1-й через декоратор и 2-й через кастомный класс.
#         Последний подходит для более серьезной логики (увесистой).
#
#         1-й:
#         # ---------------------------------------------------------------------
#             from src.run_app import app
#
#             @app.middleware("http")
#             async def set_session_middleware(request: Request, call_next):
#
#                 response = await call_next(request)
#                 return response
#
#         2-й:
#         # ---------------------------------------------------------------------
#             * Простой Middleware:
#
#                 ** Переопределяем метод dispatch:
#
#                     async def dispatch(self, request: Request, call_next):
#                         response = await call_next(request)
#                         return response
# """
#
# from fastapi import Request, Response
# from starlette.middleware.base import BaseHTTPMiddleware
# from starlette.status import HTTP_403_FORBIDDEN
#
# from src.api.core.db.db_clients.init_db_client import db_client
#
#
# # ======================================================================================================================
# # todo Не работает \ не протестировано.
# class DBSessionMiddleware(BaseHTTPMiddleware):
#     """
#         Для более тяжелых реализаций.
#         Промежуточный слой сессии с базой данных.
#     """
#
#     async def dispatch(self, request: Request, call_next):
#         """
#             Промежуточный слой: session_middleware.
#         """
#         # Создаем сессию и прикрепляем к запросу
#         session = db_client.session_dependency()
#         # Прикрепляем сессию к запросу
#         request.state.db = session
#         response = await call_next(request)
#         return response
#
#
# class CheckIpMiddleware(BaseHTTPMiddleware):
#     """
#         Промежуточный слой верификации доступа по ip.
#     """
#
#     async def dispatch(self, request: Request, call_next):
#         """
#             Промежуточный слой: logging_middleware.
#         """
#
#         ip_address = request.client.host
#         print(f'Запрос, IP ADDRESS: [{ip_address}]')
#
#         # todo добавить динамическую подгруздку ips
#         if ip_address not in ['localhost', ]:
#             return Response(
#                 # Возвращаете 404 (Not Found) вместо 403 (Forbidden) или 429 (Too Many Requests)
#                 status_code=HTTP_403_FORBIDDEN,  # 429
#                 # {"detail": f"⛔️ Доступ для ip [{ip_address}] закрыт!"}
#                 content=f'⛔️ Доступ для ip [{ip_address}] закрыт!'
#             )
#
#         return await call_next(request)
