from ...utils import db
from .base_dao import BaseDAO
from ..domain.entities import Department
from ..domain.entities import Employee


class DepartmentDAO(BaseDAO):
    table = "departments"
    pk = "department_id"
    entity = Department
    columns = ("department_name", "office_id",)
    select = (
        "SELECT t.department_id, t.department_name, t.office_id, o.city AS office_city FROM "
        "departments t JOIN offices o ON o.office_id = t.office_id"
    )

    def find_by_office(self, office_id):
        rows = db.query_all(f"{self.select} WHERE t.office_id = %s ORDER BY t.department_id", (office_id,))
        return [self.entity.from_row(r) for r in rows]


class EmployeeDAO(BaseDAO):
    table = "employees"
    pk = "employee_id"
    entity = Employee
    columns = ("first_name", "last_name", "email", "job_title", "department_id",)
    select = (
        "SELECT t.employee_id, t.first_name, t.last_name, t.email, t.job_title, t.department_id, "
        "d.department_name AS department_name FROM employees t JOIN departments d ON "
        "d.department_id = t.department_id"
    )

    def find_by_department(self, department_id):
        rows = db.query_all(f"{self.select} WHERE t.department_id = %s ORDER BY t.employee_id", (department_id,))
        return [self.entity.from_row(r) for r in rows]
