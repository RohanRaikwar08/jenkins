from .base_dao import BaseDAO
from ..models import  Employee
from ..utility.data_validator import DataValidator


class EmployeeDAO(BaseDAO):

    def get_unique_key(self):
        return "employee_id"

    def get_model(self):
        return Employee

    def get_label(self):
        return "employee_id"

    def get_where_clause(self, query, params):
        value = params.get("employee_id", "")

        if DataValidator.is_not_null(value):
            query = query.filter(employee_id__istartswith=value.strip())

        return query