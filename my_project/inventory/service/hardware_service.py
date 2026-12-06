from ..domain.dto import HardwareItemDTO, AssignedEmployeeDTO, ItemWithEmployeesDTO
from .base_service import BaseService
from .validation import Field
from ..domain.dto import ComputerConfigurationDTO
from ...utils.errors import ConflictError, ValidationError
from ..domain.dto import AssignmentDTO


STATUSES = ("Available", "In Use", "Repair", "Decommissioned")


class HardwareItemService(BaseService):
    label = "Hardware item"
    dto = HardwareItemDTO
    fields = (
        Field("serial_number", "str", max_len=100),
        Field("inventory_number", "str", max_len=100),
        Field("model_id", "int", ref=True),
        Field("status", "enum", required=False, default="Available", choices=STATUSES),
        Field("purchase_date", "date"),
    )

    def get_employees(self, item_id, active_only=False):
        self._get_or_404(item_id)
        links = self.assignment_dao.find_links(item_id=item_id, active_only=active_only)
        return [AssignedEmployeeDTO.from_entity(link) for link in links]

    def get_all_with_employees(self, active_only=False):
        by_item = {}
        for link in self.assignment_dao.find_links(active_only=active_only):
            by_item.setdefault(link.item_id, []).append(AssignedEmployeeDTO.from_entity(link))
        return [ItemWithEmployeesDTO(**self._to_dto(i).to_dict() | {"employees": by_item.get(i.item_id, [])})
                for i in self.dao.find_all()]


class ComputerConfigurationService(BaseService):
    label = "Configuration"
    dto = ComputerConfigurationDTO
    fields = (
        Field("item_id", "int", ref=True),
        Field("cpu_id", "int", ref=True),
        Field("ram_gb", "int", min_value=1, max_value=65535),
        Field("storage_gb", "int", min_value=1, max_value=10000000),
        Field("os", "str", max_len=50),
    )


class AssignmentService(BaseService):
    label = "Assignment"
    dto = AssignmentDTO
    fields = (
        Field("item_id", "int", ref=True),
        Field("employee_id", "int", ref=True),
        Field("workplace_id", "int", required=False, ref=True),
        Field("assigned_date", "date"),
        Field("return_date", "date", required=False),
    )

    def before_save(self, clean, record_id):
        if clean["return_date"] is not None and clean["return_date"] < clean["assigned_date"]:
            raise ValidationError("Field 'return_date' must not be earlier than 'assigned_date'")
        if clean["return_date"] is None:  
            if record_id is None:
                status = self.item_dao.find_by_id(clean["item_id"]).status
                if status in ("Repair", "Decommissioned"):
                    raise ConflictError(f"Item with status '{status}' cannot be assigned")
            if self.dao.has_active(clean["item_id"], record_id or 0):
                raise ConflictError("Item is already assigned to another employee")

    def after_save(self, clean, record_id):
        item = self.item_dao.find_by_id(clean["item_id"])
        if clean["return_date"] is None and item.status == "Available":
            self.item_dao.set_status(item.item_id, "In Use")
        elif clean["return_date"] is not None and item.status == "In Use" \
                and not self.dao.has_active(item.item_id):
            self.item_dao.set_status(item.item_id, "Available")
