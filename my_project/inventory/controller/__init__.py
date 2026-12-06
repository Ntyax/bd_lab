from ..dao import (AssignmentDAO, ComputerConfigurationDAO, DepartmentDAO, EmployeeDAO,
                   EquipmentModelDAO, EquipmentTypeDAO, HardwareItemDAO, ManufacturerDAO,
                   OfficeDAO, ProcessorDAO, WorkplaceDAO)
from ..service import (AssignmentService, ComputerConfigurationService, DepartmentService,
                       EmployeeService, EquipmentModelService, EquipmentTypeService,
                       HardwareItemService, ManufacturerService, OfficeService,
                       ProcessorService, WorkplaceService)

from .directory_controller import OfficeController, EquipmentTypeController, ManufacturerController, ProcessorController, WorkplaceController, ModelController
from .staff_controller import DepartmentController, EmployeeController
from .hardware_controller import ItemController, ConfigController, AssignmentController

office_dao, type_dao, manufacturer_dao, processor_dao = (
    OfficeDAO(), EquipmentTypeDAO(), ManufacturerDAO(), ProcessorDAO())
department_dao, employee_dao, workplace_dao = DepartmentDAO(), EmployeeDAO(), WorkplaceDAO()
model_dao, item_dao, config_dao, assignment_dao = (
    EquipmentModelDAO(), HardwareItemDAO(), ComputerConfigurationDAO(), AssignmentDAO())

office_ctrl = OfficeController(OfficeService(office_dao, department_dao=department_dao))
equipment_type_ctrl = EquipmentTypeController(EquipmentTypeService(type_dao))
manufacturer_ctrl = ManufacturerController(ManufacturerService(manufacturer_dao))
processor_ctrl = ProcessorController(ProcessorService(processor_dao))
department_ctrl = DepartmentController(DepartmentService(
    department_dao, {"office_id": office_dao}, employee_dao=employee_dao))
employee_ctrl = EmployeeController(EmployeeService(
    employee_dao, {"department_id": department_dao}, assignment_dao=assignment_dao))
workplace_ctrl = WorkplaceController(WorkplaceService(workplace_dao, {"office_id": office_dao}))
model_ctrl = ModelController(EquipmentModelService(
    model_dao, {"type_id": type_dao, "manufacturer_id": manufacturer_dao}))
item_ctrl = ItemController(HardwareItemService(
    item_dao, {"model_id": model_dao}, assignment_dao=assignment_dao))
config_ctrl = ConfigController(ComputerConfigurationService(
    config_dao, {"item_id": item_dao, "cpu_id": processor_dao}))
assignment_ctrl = AssignmentController(AssignmentService(
    assignment_dao, {"item_id": item_dao, "employee_id": employee_dao, "workplace_id": workplace_dao},
    item_dao=item_dao))
