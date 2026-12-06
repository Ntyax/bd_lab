from .base_dao import BaseDAO
from ..domain.entities import Office
from ..domain.entities import EquipmentType
from ..domain.entities import Manufacturer
from ..domain.entities import Processor
from ..domain.entities import Workplace
from ..domain.entities import EquipmentModel


class OfficeDAO(BaseDAO):
    table = "offices"
    pk = "office_id"
    entity = Office
    columns = ("city", "address",)
    select = (
        "SELECT t.office_id, t.city, t.address FROM offices t"
    )


class EquipmentTypeDAO(BaseDAO):
    table = "equipment_types"
    pk = "type_id"
    entity = EquipmentType
    columns = ("type_name",)
    select = (
        "SELECT t.type_id, t.type_name FROM equipment_types t"
    )


class ManufacturerDAO(BaseDAO):
    table = "manufacturers"
    pk = "manufacturer_id"
    entity = Manufacturer
    columns = ("manufacturer_name",)
    select = (
        "SELECT t.manufacturer_id, t.manufacturer_name FROM manufacturers t"
    )


class ProcessorDAO(BaseDAO):
    table = "processors"
    pk = "cpu_id"
    entity = Processor
    columns = ("cpu_name", "cpu_ghz", "cpu_cores",)
    select = (
        "SELECT t.cpu_id, t.cpu_name, t.cpu_ghz, t.cpu_cores FROM processors t"
    )


class WorkplaceDAO(BaseDAO):
    table = "workplaces"
    pk = "workplace_id"
    entity = Workplace
    columns = ("office_id", "room_number", "desk_identifier",)
    select = (
        "SELECT t.workplace_id, t.office_id, t.room_number, t.desk_identifier, o.city AS "
        "office_city FROM workplaces t JOIN offices o ON o.office_id = t.office_id"
    )


class EquipmentModelDAO(BaseDAO):
    table = "equipment_models"
    pk = "model_id"
    entity = EquipmentModel
    columns = ("model_name", "type_id", "manufacturer_id",)
    select = (
        "SELECT t.model_id, t.model_name, t.type_id, t.manufacturer_id, ty.type_name AS "
        "type_name, mf.manufacturer_name AS manufacturer_name FROM equipment_models t JOIN "
        "equipment_types ty ON ty.type_id = t.type_id JOIN manufacturers mf ON mf.manufacturer_id "
        "= t.manufacturer_id"
    )
