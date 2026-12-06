from .base_controller import CrudController, json_list
from .base_controller import CrudController


class OfficeController(CrudController):
    def get_departments_of(self, record_id):
        return json_list(self.service.get_departments(record_id))

    def get_all_with_departments_of(self):
        return json_list(self.service.get_all_with_departments())


class EquipmentTypeController(CrudController):
    pass


class ManufacturerController(CrudController):
    pass


class ProcessorController(CrudController):
    pass


class WorkplaceController(CrudController):
    pass


class ModelController(CrudController):
    pass
