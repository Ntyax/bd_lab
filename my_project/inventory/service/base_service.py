from ...utils.db import DatabaseIntegrityError
from ...utils.errors import ConflictError, NotFoundError
from . import validation as v

CONFLICT_MSG = ("Conflict: value must be unique or the record is referenced by "
                "other records (delete or change them first)")


class BaseService:
    label = "Record"
    dto = None
    fields = ()

    def __init__(self, dao, refs=None, **deps):
        self.dao = dao
        self.refs = refs or {}          
        for name, dep in deps.items():  
            setattr(self, name, dep)

    def _get_or_404(self, record_id):
        entity = self.dao.find_by_id(record_id)
        if entity is None:
            raise NotFoundError(f"{self.label} with id={record_id} not found")
        return entity

    def _to_dto(self, entity):
        return self.dto.from_entity(entity)

    def _clean(self, data, existing=None):
        v.require_json(data)
        clean = {}
        for f in self.fields:
            if f.name in data:
                value = v.parse(f, data[f.name])
            elif f.required:
                value = v.parse(f, None)
            elif existing is not None:   
                value = getattr(existing, f.name)
                value = value.isoformat() if hasattr(value, "isoformat") else value
            else:
                value = f.default
            if f.ref and value is not None and not self.refs[f.name].exists(value):
                raise NotFoundError(f"Referenced record {f.name}={value} not found")
            clean[f.name] = value
        return clean

    def before_save(self, clean, record_id):
        pass

    def after_save(self, clean, record_id):
        pass

    def get_all(self):
        return [self._to_dto(e) for e in self.dao.find_all()]

    def get(self, record_id):
        return self._to_dto(self._get_or_404(record_id))

    def create(self, data):
        clean = self._clean(data)
        self.before_save(clean, None)
        try:
            new_id = self.dao.create(clean)
        except DatabaseIntegrityError:
            raise ConflictError(CONFLICT_MSG)
        self.after_save(clean, new_id)
        return self._to_dto(self.dao.find_by_id(new_id))

    def update(self, record_id, data):
        existing = self._get_or_404(record_id)
        clean = self._clean(data, existing)
        self.before_save(clean, record_id)
        try:
            self.dao.update(record_id, clean)
        except DatabaseIntegrityError:
            raise ConflictError(CONFLICT_MSG)
        self.after_save(clean, record_id)
        return self._to_dto(self.dao.find_by_id(record_id))

    def delete(self, record_id):
        self._get_or_404(record_id)
        try:
            self.dao.delete(record_id)
        except DatabaseIntegrityError:
            raise ConflictError(CONFLICT_MSG)
