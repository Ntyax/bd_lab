from .base_controller import CrudController, json_list
from .base_controller import CrudController, active_only, json_list


class DepartmentController(CrudController):
    def get_employees_of(self, record_id):
        return json_list(self.service.get_employees(record_id))

    def get_all_with_employees_of(self):
        return json_list(self.service.get_all_with_employees())


class EmployeeController(CrudController):
    def get_items_of(self, record_id):
        return json_list(self.service.get_items(record_id, active_only()))

    def get_all_with_items_of(self):
        return json_list(self.service.get_all_with_items(active_only()))
