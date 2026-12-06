from ..controller import department_ctrl
from .base_route import crud_blueprint
from ..controller import employee_ctrl


department_bp = crud_blueprint("department", "departments", department_ctrl)

department_bp.add_url_rule("/employees", endpoint="all_with_employees", view_func=department_ctrl.get_all_with_employees_of, methods=["GET"])
department_bp.add_url_rule("/<int:record_id>/employees", endpoint="employees", view_func=department_ctrl.get_employees_of, methods=["GET"])


employee_bp = crud_blueprint("employee", "employees", employee_ctrl)

employee_bp.add_url_rule("/items", endpoint="all_with_items", view_func=employee_ctrl.get_all_with_items_of, methods=["GET"])
employee_bp.add_url_rule("/<int:record_id>/items", endpoint="items", view_func=employee_ctrl.get_items_of, methods=["GET"])
