# """
#     Модуль содержит инициализацию слоя управления бизнес логикой.
# """
# from fastapi.params import Depends
#
# from src.api.core.db.db_clients.init_db_client import db_client
# from src.api.core.services.crud_product_data import CRUDCoalProductData
# from src.api.core.services.service_layer import CoalProductService
#
# # ======================================================================================================================
# coal_service = CoalProductService(
#     CRUDCoalProductData(
#         session=db_client.session_dependency(),
#     )
# )
