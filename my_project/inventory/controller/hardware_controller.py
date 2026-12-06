from .base_controller import CrudController, active_only, json_list
from .base_controller import CrudController


class ItemController(CrudController):
    def get_employees_of(self, record_id):
        return json_list(self.service.get_employees(record_id, active_only()))

    def get_all_with_employees_of(self):
        return json_list(self.service.get_all_with_employees(active_only()))


class ConfigController(CrudController):
    pass


class AssignmentController(CrudController):
    pass
