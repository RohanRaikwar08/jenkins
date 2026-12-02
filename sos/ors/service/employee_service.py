from ..dao.employee_dao import EmployeeDAO
from ..service.base_service import BaseService


class EmployeeService(BaseService):

    def get_dao(self):
        return EmployeeDAO()