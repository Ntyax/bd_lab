from flask import jsonify, request


def body():
    return request.get_json(silent=True)


def json_list(items):
    return jsonify([i.to_dict() for i in items])


def json_one(item, status=200):
    return jsonify(item.to_dict()), status


def active_only():
    return request.args.get("active", "").lower() in ("1", "true", "yes")


class CrudController:

    def __init__(self, service):
        self.service = service

    def list_all(self):
        return json_list(self.service.get_all())

    def get_one(self, record_id):
        return json_one(self.service.get(record_id))

    def create(self):
        return json_one(self.service.create(body()), 201)

    def update(self, record_id):
        return json_one(self.service.update(record_id, body()))

    def delete(self, record_id):
        self.service.delete(record_id)
        return jsonify({"message": f"{self.service.label} {record_id} deleted"})
