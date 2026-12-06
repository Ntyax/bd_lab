from dataclasses import asdict, dataclass, field, fields
from datetime import date
from typing import List, Optional


class BaseDTO:
    @classmethod
    def from_entity(cls, entity):
        return cls(**{f.name: getattr(entity, f.name)
                      for f in fields(cls) if hasattr(entity, f.name)})

    def to_dict(self):
        return asdict(self)


@dataclass
class OfficeDTO(BaseDTO):
    office_id: int
    city: str
    address: str


@dataclass
class EquipmentTypeDTO(BaseDTO):
    type_id: int
    type_name: str


@dataclass
class ManufacturerDTO(BaseDTO):
    manufacturer_id: int
    manufacturer_name: str


@dataclass
class ProcessorDTO(BaseDTO):
    cpu_id: int
    cpu_name: str
    cpu_ghz: float
    cpu_cores: int


@dataclass
class DepartmentDTO(BaseDTO):
    department_id: int
    department_name: str
    office_id: int
    office_city: Optional[str] = None


@dataclass
class EmployeeDTO(BaseDTO):
    employee_id: int
    first_name: str
    last_name: str
    email: str
    job_title: str
    department_id: int
    department_name: Optional[str] = None


@dataclass
class WorkplaceDTO(BaseDTO):
    workplace_id: int
    office_id: int
    room_number: str
    desk_identifier: str
    office_city: Optional[str] = None


@dataclass
class EquipmentModelDTO(BaseDTO):
    model_id: int
    model_name: str
    type_id: int
    manufacturer_id: int
    type_name: Optional[str] = None
    manufacturer_name: Optional[str] = None


@dataclass
class HardwareItemDTO(BaseDTO):
    item_id: int
    serial_number: str
    inventory_number: str
    model_id: int
    status: str
    purchase_date: date
    model_name: Optional[str] = None


@dataclass
class ComputerConfigurationDTO(BaseDTO):
    config_id: int
    item_id: int
    cpu_id: int
    ram_gb: int
    storage_gb: int
    os: str
    inventory_number: Optional[str] = None
    cpu_name: Optional[str] = None


@dataclass
class AssignmentDTO(BaseDTO):
    assignment_id: int
    item_id: int
    employee_id: int
    workplace_id: Optional[int]
    assigned_date: date
    return_date: Optional[date]
    inventory_number: Optional[str] = None
    employee_first_name: Optional[str] = None
    employee_last_name: Optional[str] = None
    room_number: Optional[str] = None
    desk_identifier: Optional[str] = None



@dataclass
class AssignedItemDTO(BaseDTO):  
    assignment_id: int
    item_id: int
    inventory_number: str
    serial_number: str
    model_name: str
    status: str
    workplace_id: Optional[int]
    assigned_date: date
    return_date: Optional[date]


@dataclass
class AssignedEmployeeDTO(BaseDTO):  
    assignment_id: int
    employee_id: int
    first_name: str
    last_name: str
    email: str
    job_title: str
    workplace_id: Optional[int]
    assigned_date: date
    return_date: Optional[date]


@dataclass
class OfficeWithDepartmentsDTO(OfficeDTO):  
    departments: List[DepartmentDTO] = field(default_factory=list)


@dataclass
class DepartmentWithEmployeesDTO(DepartmentDTO):  
    employees: List[EmployeeDTO] = field(default_factory=list)


@dataclass
class EmployeeWithItemsDTO(EmployeeDTO):  
    items: List[AssignedItemDTO] = field(default_factory=list)


@dataclass
class ItemWithEmployeesDTO(HardwareItemDTO):  
    employees: List[AssignedEmployeeDTO] = field(default_factory=list)

