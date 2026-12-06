from ...utils import db
from .base_dao import BaseDAO
from ..domain.entities import HardwareItem
from ..domain.entities import ComputerConfiguration
from ..domain.entities import Assignment, AssignmentLink


class HardwareItemDAO(BaseDAO):
    table = "hardware_items"
    pk = "item_id"
    entity = HardwareItem
    columns = ("serial_number", "inventory_number", "model_id", "status", "purchase_date",)
    select = (
        "SELECT t.item_id, t.serial_number, t.inventory_number, t.model_id, t.status, "
        "t.purchase_date, m.model_name AS model_name FROM hardware_items t JOIN equipment_models "
        "m ON m.model_id = t.model_id"
    )

    def set_status(self, item_id, status):
        db.execute("UPDATE hardware_items SET status = %s WHERE item_id = %s", (status, item_id))


class ComputerConfigurationDAO(BaseDAO):
    table = "computer_configurations"
    pk = "config_id"
    entity = ComputerConfiguration
    columns = ("item_id", "cpu_id", "ram_gb", "storage_gb", "os",)
    select = (
        "SELECT t.config_id, t.item_id, t.cpu_id, t.ram_gb, t.storage_gb, t.os, "
        "h.inventory_number AS inventory_number, p.cpu_name AS cpu_name FROM "
        "computer_configurations t JOIN hardware_items h ON h.item_id = t.item_id JOIN processors "
        "p ON p.cpu_id = t.cpu_id"
    )


_LINK_SELECT = (
    "SELECT t.assignment_id, t.item_id, t.employee_id, t.workplace_id, t.assigned_date, "
    "t.return_date, h.serial_number, h.inventory_number, h.status, m.model_name, "
    "e.first_name, e.last_name, e.email, e.job_title "
    "FROM equipment_assignments t "
    "JOIN hardware_items h ON h.item_id = t.item_id "
    "JOIN equipment_models m ON m.model_id = h.model_id "
    "JOIN employees e ON e.employee_id = t.employee_id"
)



class AssignmentDAO(BaseDAO):
    table = "equipment_assignments"
    pk = "assignment_id"
    entity = Assignment
    columns = ("item_id", "employee_id", "workplace_id", "assigned_date", "return_date",)
    select = (
        "SELECT t.assignment_id, t.item_id, t.employee_id, t.workplace_id, t.assigned_date, "
        "t.return_date, h.inventory_number AS inventory_number, e.first_name AS "
        "employee_first_name, e.last_name AS employee_last_name, w.room_number AS room_number, "
        "w.desk_identifier AS desk_identifier FROM equipment_assignments t JOIN hardware_items h "
        "ON h.item_id = t.item_id JOIN employees e ON e.employee_id = t.employee_id LEFT JOIN "
        "workplaces w ON w.workplace_id = t.workplace_id"
    )

    def has_active(self, item_id, exclude_id=0):
        row = db.query_one(
            "SELECT 1 AS found FROM equipment_assignments "
            "WHERE item_id = %s AND return_date IS NULL AND assignment_id <> %s",
            (item_id, exclude_id))
        return row is not None

    def find_links(self, employee_id=None, item_id=None, active_only=False):
        sql = _LINK_SELECT + " WHERE 1 = 1"
        params = []
        if employee_id is not None:
            sql += " AND t.employee_id = %s"
            params.append(employee_id)
        if item_id is not None:
            sql += " AND t.item_id = %s"
            params.append(item_id)
        if active_only:
            sql += " AND t.return_date IS NULL"
        rows = db.query_all(sql + " ORDER BY t.assignment_id", tuple(params))
        return [AssignmentLink.from_row(r) for r in rows]
