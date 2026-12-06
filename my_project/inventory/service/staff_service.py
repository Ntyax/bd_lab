from ..domain.dto import DepartmentDTO, EmployeeDTO, DepartmentWithEmployeesDTO
from .base_service import BaseService
from .validation import Field
from ..domain.dto import EmployeeDTO, AssignedItemDTO, EmployeeWithItemsDTO


class DepartmentService(BaseService):
    label = "Department"
    dto = DepartmentDTO
    fields = (
        Field("department_name", "str", max_len=100),
        Field("office_id", "int", ref=True),
    )

    def get_employees(self, department_id):
        self._get_or_404(department_id)
        return [EmployeeDTO.from_entity(e) for e in self.employee_dao.find_by_department(department_id)]

    def get_all_with_employees(self):
        by_dep = {}
        for e in self.employee_dao.find_all():
            by_dep.setdefault(e.department_id, []).append(EmployeeDTO.from_entity(e))
        return [DepartmentWithEmployeesDTO(**self._to_dto(d).to_dict() | {"employees": by_dep.get(d.department_id, [])})
                for d in self.dao.find_all()]


class EmployeeService(BaseService):
    label = "Employee"
    dto = EmployeeDTO
    fields = (
        Field("first_name", "str", max_len=50),
        Field("last_name", "str", max_len=50),
        Field("email", "email", max_len=100),
        Field("job_title", "str", max_len=100),
        Field("department_id", "int", ref=True),
    )

    def get_items(self, employee_id, active_only=False):
        self._get_or_404(employee_id)
        links = self.assignment_dao.find_links(employee_id=employee_id, active_only=active_only)
        return [AssignedItemDTO.from_entity(link) for link in links]

    def get_all_with_items(self, active_only=False):
        by_emp = {}
        for link in self.assignment_dao.find_links(active_only=active_only):
            by_emp.setdefault(link.employee_id, []).append(AssignedItemDTO.from_entity(link))
        return [EmployeeWithItemsDTO(**self._to_dto(e).to_dict() | {"items": by_emp.get(e.employee_id, [])})
                for e in self.dao.find_all()]
