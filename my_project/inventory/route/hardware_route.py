from ..controller import item_ctrl
from .base_route import crud_blueprint
from ..controller import config_ctrl
from ..controller import assignment_ctrl


item_bp = crud_blueprint("item", "items", item_ctrl)

item_bp.add_url_rule("/employees", endpoint="all_with_employees", view_func=item_ctrl.get_all_with_employees_of, methods=["GET"])
item_bp.add_url_rule("/<int:record_id>/employees", endpoint="employees", view_func=item_ctrl.get_employees_of, methods=["GET"])


config_bp = crud_blueprint("config", "configurations", config_ctrl)


assignment_bp = crud_blueprint("assignment", "assignments", assignment_ctrl)
