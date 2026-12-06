from .directory_route import office_bp, equipment_type_bp, manufacturer_bp, processor_bp, workplace_bp, model_bp
from .staff_route import department_bp, employee_bp
from .hardware_route import item_bp, config_bp, assignment_bp

all_blueprints = (office_bp, equipment_type_bp, manufacturer_bp, processor_bp, workplace_bp, model_bp, department_bp, employee_bp, item_bp, config_bp, assignment_bp)
