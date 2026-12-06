from ..domain.dto import OfficeDTO, DepartmentDTO, OfficeWithDepartmentsDTO
from .base_service import BaseService
from .validation import Field
from ..domain.dto import EquipmentTypeDTO
from ..domain.dto import ManufacturerDTO
from ..domain.dto import ProcessorDTO
from ..domain.dto import WorkplaceDTO
from ..domain.dto import EquipmentModelDTO


class OfficeService(BaseService):
    label = "Office"
    dto = OfficeDTO
    fields = (
        Field("city", "str", max_len=100),
        Field("address", "str", max_len=255),
    )

    def get_departments(self, office_id):
        self._get_or_404(office_id)
        return [DepartmentDTO.from_entity(d) for d in self.department_dao.find_by_office(office_id)]

    def get_all_with_departments(self):
        by_office = {}
        for d in self.department_dao.find_all():
            by_office.setdefault(d.office_id, []).append(DepartmentDTO.from_entity(d))
        return [OfficeWithDepartmentsDTO(**self._to_dto(o).to_dict() | {"departments": by_office.get(o.office_id, [])})
                for o in self.dao.find_all()]


class EquipmentTypeService(BaseService):
    label = "Equipment type"
    dto = EquipmentTypeDTO
    fields = (
        Field("type_name", "str", max_len=100),
    )


class ManufacturerService(BaseService):
    label = "Manufacturer"
    dto = ManufacturerDTO
    fields = (
        Field("manufacturer_name", "str", max_len=100),
    )


class ProcessorService(BaseService):
    label = "Processor"
    dto = ProcessorDTO
    fields = (
        Field("cpu_name", "str", max_len=100),
        Field("cpu_ghz", "number", min_value=0.1, max_value=99.9),
        Field("cpu_cores", "int", min_value=1, max_value=127),
    )


class WorkplaceService(BaseService):
    label = "Workplace"
    dto = WorkplaceDTO
    fields = (
        Field("office_id", "int", ref=True),
        Field("room_number", "str", max_len=50),
        Field("desk_identifier", "str", max_len=50),
    )


class EquipmentModelService(BaseService):
    label = "Equipment model"
    dto = EquipmentModelDTO
    fields = (
        Field("model_name", "str", max_len=100),
        Field("type_id", "int", ref=True),
        Field("manufacturer_id", "int", ref=True),
    )
