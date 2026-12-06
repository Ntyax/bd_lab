import sqlite3

SCHEMA = """
PRAGMA foreign_keys = ON;
CREATE TABLE offices (office_id INTEGER PRIMARY KEY AUTOINCREMENT, city TEXT NOT NULL, address TEXT NOT NULL);
CREATE TABLE equipment_types (type_id INTEGER PRIMARY KEY AUTOINCREMENT, type_name TEXT UNIQUE NOT NULL);
CREATE TABLE manufacturers (manufacturer_id INTEGER PRIMARY KEY AUTOINCREMENT, manufacturer_name TEXT UNIQUE NOT NULL);
CREATE TABLE processors (cpu_id INTEGER PRIMARY KEY AUTOINCREMENT, cpu_name TEXT UNIQUE NOT NULL,
    cpu_ghz REAL NOT NULL, cpu_cores INTEGER NOT NULL);
CREATE TABLE departments (department_id INTEGER PRIMARY KEY AUTOINCREMENT, department_name TEXT NOT NULL,
    office_id INTEGER NOT NULL REFERENCES offices(office_id) ON DELETE CASCADE);
CREATE TABLE employees (employee_id INTEGER PRIMARY KEY AUTOINCREMENT, first_name TEXT NOT NULL,
    last_name TEXT NOT NULL, email TEXT UNIQUE NOT NULL, job_title TEXT NOT NULL,
    department_id INTEGER NOT NULL REFERENCES departments(department_id) ON DELETE CASCADE);
CREATE TABLE workplaces (workplace_id INTEGER PRIMARY KEY AUTOINCREMENT,
    office_id INTEGER NOT NULL REFERENCES offices(office_id) ON DELETE CASCADE,
    room_number TEXT NOT NULL, desk_identifier TEXT NOT NULL);
CREATE TABLE equipment_models (model_id INTEGER PRIMARY KEY AUTOINCREMENT, model_name TEXT NOT NULL,
    type_id INTEGER NOT NULL REFERENCES equipment_types(type_id),
    manufacturer_id INTEGER NOT NULL REFERENCES manufacturers(manufacturer_id));
CREATE TABLE hardware_items (item_id INTEGER PRIMARY KEY AUTOINCREMENT, serial_number TEXT UNIQUE NOT NULL,
    inventory_number TEXT UNIQUE NOT NULL, model_id INTEGER NOT NULL REFERENCES equipment_models(model_id),
    status TEXT NOT NULL DEFAULT 'Available', purchase_date TEXT NOT NULL);
CREATE TABLE computer_configurations (config_id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id INTEGER UNIQUE NOT NULL REFERENCES hardware_items(item_id) ON DELETE CASCADE,
    cpu_id INTEGER NOT NULL REFERENCES processors(cpu_id), ram_gb INTEGER NOT NULL,
    storage_gb INTEGER NOT NULL, os TEXT NOT NULL);
CREATE TABLE equipment_assignments (assignment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_id INTEGER NOT NULL REFERENCES hardware_items(item_id),
    employee_id INTEGER NOT NULL REFERENCES employees(employee_id),
    workplace_id INTEGER REFERENCES workplaces(workplace_id),
    assigned_date TEXT NOT NULL, return_date TEXT);

INSERT INTO offices (city, address) VALUES ('Київ', 'вул. Хрещатик, 15'), ('Львів', 'вул. Наукова, 35');
INSERT INTO departments (department_name, office_id) VALUES ('Розробка ПЗ', 1), ('QA', 1), ('HR', 2);
INSERT INTO employees (first_name, last_name, email, job_title, department_id) VALUES
 ('Олександр', 'Петренко', 'o.petrenko@company.com', 'Senior Developer', 1),
 ('Марія', 'Коваленко', 'm.kovalenko@company.com', 'Junior Developer', 1),
 ('Іван', 'Шевченко', 'i.shevchenko@company.com', 'QA Engineer', 2);
INSERT INTO workplaces (office_id, room_number, desk_identifier) VALUES (1, 'Кімната 402', 'Стіл №12');
INSERT INTO equipment_types (type_name) VALUES ('Ноутбук');
INSERT INTO manufacturers (manufacturer_name) VALUES ('Dell');
INSERT INTO equipment_models (model_name, type_id, manufacturer_id) VALUES ('Latitude 5520', 1, 1);
INSERT INTO processors (cpu_name, cpu_ghz, cpu_cores) VALUES ('Intel Core i7-1185G7', 3.0, 4);
INSERT INTO hardware_items (serial_number, inventory_number, model_id, status, purchase_date) VALUES
 ('SN-1', 'INV-0001', 1, 'In Use', '2024-01-15'),
 ('SN-2', 'INV-0002', 1, 'Available', '2023-05-10'),
 ('SN-3', 'INV-0003', 1, 'Repair', '2022-11-12');
INSERT INTO computer_configurations (item_id, cpu_id, ram_gb, storage_gb, os) VALUES (1, 1, 16, 512, 'Windows 11 Pro');
INSERT INTO equipment_assignments (item_id, employee_id, workplace_id, assigned_date, return_date) VALUES
 (1, 1, 1, '2024-02-01', NULL),
 (1, 2, NULL, '2023-01-10', '2023-12-20');
"""


class _Cursor:
    def __init__(self, cur):
        self._cur = cur

    def execute(self, sql, params=()):
        self._cur.execute(sql.replace("%s", "?"), params)

    def fetchall(self):
        return [dict(r) for r in self._cur.fetchall()]

    lastrowid = property(lambda self: self._cur.lastrowid)
    rowcount = property(lambda self: self._cur.rowcount)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self._cur.close()


class FakeConnection:
    def __init__(self):
        self._c = sqlite3.connect(":memory:", check_same_thread=False)
        self._c.row_factory = sqlite3.Row
        self._c.executescript(SCHEMA)

    def cursor(self):
        return _Cursor(self._c.cursor())

    def commit(self):
        self._c.commit()

    def rollback(self):
        self._c.rollback()

    def close(self):  
        self._c.commit()
