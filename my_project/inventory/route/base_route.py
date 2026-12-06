from flask import Blueprint


def crud_blueprint(name, prefix, controller):
    bp = Blueprint(name, __name__, url_prefix=f"/api/{prefix}")
    bp.add_url_rule("", endpoint="list", view_func=controller.list_all, methods=["GET"])
    bp.add_url_rule("", endpoint="create", view_func=controller.create, methods=["POST"])
    bp.add_url_rule("/<int:record_id>", endpoint="get", view_func=controller.get_one, methods=["GET"])
    bp.add_url_rule("/<int:record_id>", endpoint="update", view_func=controller.update, methods=["PUT"])
    bp.add_url_rule("/<int:record_id>", endpoint="delete", view_func=controller.delete, methods=["DELETE"])
    return bp
