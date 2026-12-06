from dataclasses import dataclass, fields
from datetime import date
from typing import Optional


class Entity:
    @classmethod
    def from_row(cls, row):
        names = {f.name for f in fields(cls)}
        return cls(**{k: v for k, v in row.items() if k in names})


@dataclass
class Office(Entity):
    office_id: Optional[int]
    city: str
    address: str


@dataclass
class EquipmentType(Entity):
    type_id: Optional[int]
    type_name: str


@dataclass
class Manufacturer(Entity):
    manufacturer_id: Optional[int]
    manufacturer_name: str


@dataclass
class Processor(Entity):
    cpu_id: Optional[int]
    cpu_name: str
    cpu_ghz: float
    cpu_cores: int


@dataclass
class Department(Entity):
    department_id: Optional[int]
    department_name: str
    office_id: int
    office_city: Optional[str] = None


@dataclass
class Employee(Entity):
    employee_id: Optional[int]
    first_name: str
    last_name: str
    email: str
    job_title: str
    department_id: int
    department_name: Optional[str] = None


@dataclass
class Workplace(Entity):
    workplace_id: Optional[int]
    office_id: int
    room_number: str
    desk_identifier: str
    office_city: Optional[str] = None


@dataclass
class EquipmentModel(Entity):
    model_id: Optional[int]
    model_name: str
    type_id: int
    manufacturer_id: int
    type_name: Optional[str] = None
    manufacturer_name: Optional[str] = None


@dataclass
class HardwareItem(Entity):
    item_id: Optional[int]
    serial_number: str
    inventory_number: str
    model_id: int
    status: str
    purchase_date: date
    model_name: Optional[str] = None


@dataclass
class ComputerConfiguration(Entity):
    config_id: Optional[int]
    item_id: int
    cpu_id: int
    ram_gb: int
    storage_gb: int
    os: str
    inventory_number: Optional[str] = None
    cpu_name: Optional[str] = None


@dataclass
class Assignment(Entity):
    assignment_id: Optional[int]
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
class AssignmentLink(Entity):
    assignment_id: int
    item_id: int
    employee_id: int
    workplace_id: Optional[int]
    assigned_date: date
    return_date: Optional[date]
    serial_number: str
    inventory_number: str
    status: str
    model_name: str
    first_name: str
    last_name: str
    email: str
    job_title: str

