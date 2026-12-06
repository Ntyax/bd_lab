from ..controller import office_ctrl
from .base_route import crud_blueprint
from ..controller import equipment_type_ctrl
from ..controller import manufacturer_ctrl
from ..controller import processor_ctrl
from ..controller import workplace_ctrl
from ..controller import model_ctrl


office_bp = crud_blueprint("office", "offices", office_ctrl)

office_bp.add_url_rule("/departments", endpoint="all_with_departments", view_func=office_ctrl.get_all_with_departments_of, methods=["GET"])
office_bp.add_url_rule("/<int:record_id>/departments", endpoint="departments", view_func=office_ctrl.get_departments_of, methods=["GET"])


equipment_type_bp = crud_blueprint("equipment_type", "equipment-types", equipment_type_ctrl)


manufacturer_bp = crud_blueprint("manufacturer", "manufacturers", manufacturer_ctrl)


processor_bp = crud_blueprint("processor", "processors", processor_ctrl)


workplace_bp = crud_blueprint("workplace", "workplaces", workplace_ctrl)


model_bp = crud_blueprint("model", "models", model_ctrl)
