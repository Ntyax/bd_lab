import sqlite3
import unittest

from my_project import create_app
from my_project.utils import db
from tests.db_stub import FakeConnection


class ApiTest(unittest.TestCase):
    def setUp(self):
        db.INTEGRITY_ERRORS = (sqlite3.IntegrityError,)
        conn = FakeConnection()
        app = create_app({"TESTING": True, "DB_CONNECTION_FACTORY": lambda: conn})
        self.client = app.test_client()

    def get(self, url):
        r = self.client.get(url)
        self.assertEqual(r.status_code, 200, r.get_data(as_text=True))
        return r.get_json()

    def test_office_crud(self):
        self.assertEqual(len(self.get("/api/offices")), 2)
        r = self.client.post("/api/offices", json={"city": "Харків", "address": "пл. Свободи, 5"})
        self.assertEqual(r.status_code, 201)
        oid = r.get_json()["office_id"]
        r = self.client.put(f"/api/offices/{oid}", json={"city": "Харків", "address": "нова адреса"})
        self.assertEqual(r.get_json()["address"], "нова адреса")
        self.assertEqual(self.client.delete(f"/api/offices/{oid}").status_code, 200)
        self.assertEqual(self.client.get(f"/api/offices/{oid}").status_code, 404)

    def test_validation_errors(self):
        self.assertEqual(self.client.post("/api/offices", json={"city": ""}).status_code, 400)
        self.assertEqual(self.client.post("/api/offices", data="not json").status_code, 400)
        bad = {"first_name": "A", "last_name": "B", "email": "bad", "job_title": "X", "department_id": 1}
        self.assertEqual(self.client.post("/api/employees", json=bad).status_code, 400)
        r = self.client.post("/api/processors", json={"cpu_name": "X", "cpu_ghz": 3.2, "cpu_cores": 0})
        self.assertEqual(r.status_code, 400)

    def test_foreign_key_and_conflicts(self):
        emp = {"first_name": "Тарас", "last_name": "Бондар", "email": "t@company.com",
               "job_title": "DevOps", "department_id": 999}
        self.assertEqual(self.client.post("/api/employees", json=emp).status_code, 404)  
        emp["department_id"] = 1
        self.assertEqual(self.client.post("/api/employees", json=emp).status_code, 201)
        self.assertEqual(self.client.post("/api/employees", json=emp).status_code, 409)  
        self.assertEqual(self.client.delete("/api/offices/1").status_code, 409)
        self.assertEqual(self.client.get("/api/offices").get_json().__len__(), 2)  
        self.assertEqual(self.client.delete("/api/items/1").status_code, 409)

    def test_all_tables_readable(self):
        for url in ("offices", "equipment-types", "manufacturers", "processors", "departments",
                    "employees", "workplaces", "models", "items", "configurations", "assignments"):
            self.assertGreaterEqual(len(self.get(f"/api/{url}")), 1, url)

    def test_joined_fields_and_formats(self):
        item = self.get("/api/items/1")
        self.assertEqual(item["model_name"], "Latitude 5520")
        cfg = self.get("/api/configurations/1")
        self.assertEqual((cfg["inventory_number"], cfg["cpu_name"]), ("INV-0001", "Intel Core i7-1185G7"))
        a = self.get("/api/assignments/1")
        self.assertEqual((a["employee_last_name"], a["room_number"]), ("Петренко", "Кімната 402"))

    def test_item_default_status_and_partial_update(self):
        new = {"serial_number": "SN-9", "inventory_number": "INV-9", "model_id": 1, "purchase_date": "2024-06-01"}
        r = self.client.post("/api/items", json=new)
        self.assertEqual((r.status_code, r.get_json()["status"]), (201, "Available"))
        iid = r.get_json()["item_id"]
        new["status"] = "Repair"
        self.client.put(f"/api/items/{iid}", json=new)
        del new["status"]  
        self.assertEqual(self.client.put(f"/api/items/{iid}", json=new).get_json()["status"], "Repair")
        new["status"] = "Broken"
        self.assertEqual(self.client.put(f"/api/items/{iid}", json=new).status_code, 400)

    def test_many_to_one(self):
        names = [e["last_name"] for e in self.get("/api/departments/1/employees")]
        self.assertEqual(names, ["Петренко", "Коваленко"])
        self.assertEqual([len(d["employees"]) for d in self.get("/api/departments/employees")], [2, 1, 0])
        self.assertEqual(len(self.get("/api/offices/1/departments")), 2)
        self.assertEqual([len(o["departments"]) for o in self.get("/api/offices/departments")], [2, 1])
        self.assertEqual(self.client.get("/api/departments/99/employees").status_code, 404)

    def test_many_to_many(self):
        self.assertEqual(len(self.get("/api/employees/1/items")), 1)
        self.assertEqual(len(self.get("/api/employees/2/items")), 1)           
        self.assertEqual(len(self.get("/api/employees/2/items?active=true")), 0)
        self.assertEqual(len(self.get("/api/items/1/employees")), 2)
        self.assertEqual(len(self.get("/api/items/1/employees?active=true")), 1)
        self.assertEqual([len(e["items"]) for e in self.get("/api/employees/items")], [1, 1, 0])
        self.assertEqual([len(i["employees"]) for i in self.get("/api/items/employees")], [2, 0, 0])
        first = self.get("/api/employees/1/items")[0]
        self.assertEqual((first["inventory_number"], first["return_date"]), ("INV-0001", None))

    def test_assignment_rules(self):
        base = {"employee_id": 3, "assigned_date": "2024-07-01"}
        self.assertEqual(self.client.post("/api/assignments", json={**base, "item_id": 3}).status_code, 409)
        self.assertEqual(self.client.post("/api/assignments", json={**base, "item_id": 1}).status_code, 409)
        r = self.client.post("/api/assignments", json={**base, "item_id": 2, "return_date": "2024-01-01"})
        self.assertEqual(r.status_code, 400)
        r = self.client.post("/api/assignments", json={**base, "item_id": 2, "workplace_id": 1})
        self.assertEqual(r.status_code, 201)
        aid = r.get_json()["assignment_id"]
        self.assertEqual(self.get("/api/items/2")["status"], "In Use")
        r = self.client.put(f"/api/assignments/{aid}", json={**base, "item_id": 2, "return_date": "2024-08-01"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(self.get("/api/items/2")["status"], "Available")


if __name__ == "__main__":
    unittest.main()
