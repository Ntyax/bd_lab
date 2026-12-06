from ...utils import db


class BaseDAO:
    table = None
    pk = None
    entity = None
    columns = ()   
    select = None  

    def find_all(self):
        rows = db.query_all(f"{self.select} ORDER BY t.{self.pk}")
        return [self.entity.from_row(r) for r in rows]

    def find_by_id(self, record_id):
        row = db.query_one(f"{self.select} WHERE t.{self.pk} = %s", (record_id,))
        return self.entity.from_row(row) if row else None

    def exists(self, record_id):
        row = db.query_one(f"SELECT 1 AS found FROM {self.table} WHERE {self.pk} = %s", (record_id,))
        return row is not None

    def create(self, data):
        cols = ", ".join(self.columns)
        marks = ", ".join(["%s"] * len(self.columns))
        new_id, _ = db.execute(f"INSERT INTO {self.table} ({cols}) VALUES ({marks})",
                               tuple(data.get(c) for c in self.columns))
        return new_id

    def update(self, record_id, data):
        sets = ", ".join(f"{c} = %s" for c in self.columns)
        _, count = db.execute(f"UPDATE {self.table} SET {sets} WHERE {self.pk} = %s",
                              tuple(data.get(c) for c in self.columns) + (record_id,))
        return count

    def delete(self, record_id):
        _, count = db.execute(f"DELETE FROM {self.table} WHERE {self.pk} = %s", (record_id,))
        return count
