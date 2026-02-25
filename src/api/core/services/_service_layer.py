# """
#     Модуль содержит слой управления бизнес логикой (извлечением данных).
# """
# from src.api.core.services.crud_product_data import CRUDCoalProductData
#
#
# # ======================================================================================================================
# class CoalProductService:
#     """
#         Класс управления слоем бизнес логики.
#     """
#
#     def __init__(self, coal_product_data: CRUDCoalProductData):
#         self.coal_product_data = coal_product_data
#
#     async def get_district_expense_coal_month(self, year: int, month: int):
#         """
#             Данные по углю за месяц по ФО.
#             :param year:
#             :param month:
#             :return:
#         """
#         return await self.coal_product_data.get_expense_coal_federal_district_by_month_core(year=year, month=month)
#
# # ======================================================================================================================
