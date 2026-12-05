DROP DATABASE IF EXISTS it_equipment_inventory;
CREATE DATABASE it_equipment_inventory CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE it_equipment_inventory;

-- Таблиця офісів
CREATE TABLE offices (
    office_id INT AUTO_INCREMENT PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    address VARCHAR(255) NOT NULL
) ENGINE=InnoDB;

-- Таблиця відділів
CREATE TABLE departments (
    department_id INT AUTO_INCREMENT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL,
    office_id INT NOT NULL,
    FOREIGN KEY (office_id) REFERENCES offices(office_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Таблиця працівників (+ job_title - посада)
CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    job_title VARCHAR(100) NOT NULL,
    department_id INT NOT NULL,
    FOREIGN KEY (department_id) REFERENCES departments(department_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Таблиця типів обладнання
CREATE TABLE equipment_types (
    type_id INT AUTO_INCREMENT PRIMARY KEY,
    type_name VARCHAR(100) UNIQUE NOT NULL
) ENGINE=InnoDB;

-- Таблиця виробників
CREATE TABLE manufacturers (
    manufacturer_id INT AUTO_INCREMENT PRIMARY KEY,
    manufacturer_name VARCHAR(100) UNIQUE NOT NULL
) ENGINE=InnoDB;

-- Таблиця моделей обладнання
CREATE TABLE equipment_models (
    model_id INT AUTO_INCREMENT PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL,
    type_id INT NOT NULL,
    manufacturer_id INT NOT NULL,
    FOREIGN KEY (type_id) REFERENCES equipment_types(type_id),
    FOREIGN KEY (manufacturer_id) REFERENCES manufacturers(manufacturer_id)
) ENGINE=InnoDB;

-- Таблиця конкретних одиниць техніки (обладнання)
CREATE TABLE hardware_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    serial_number VARCHAR(100) UNIQUE NOT NULL,
    inventory_number VARCHAR(100) UNIQUE NOT NULL,
    model_id INT NOT NULL,
    status ENUM('Available', 'In Use', 'Repair', 'Decommissioned') DEFAULT 'Available',
    purchase_date DATE NOT NULL,
    FOREIGN KEY (model_id) REFERENCES equipment_models(model_id)
) ENGINE=InnoDB;

-- Таблиця характеристик комп'ютерів (конфігурації)
-- cpu_ghz (частота процесора, ГГц) і cpu_cores (кількість ядер)
CREATE TABLE computer_configurations (
    config_id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT UNIQUE NOT NULL,
    cpu VARCHAR(100) NOT NULL,
    cpu_ghz DECIMAL(3,1) NOT NULL,
    cpu_cores TINYINT NOT NULL,
    ram_gb INT NOT NULL,
    storage_gb INT NOT NULL,
    os VARCHAR(50) NOT NULL,
    FOREIGN KEY (item_id) REFERENCES hardware_items(item_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- 9. Таблиця робочих місць
CREATE TABLE workplaces (
    workplace_id INT AUTO_INCREMENT PRIMARY KEY,
    office_id INT NOT NULL,
    room_number VARCHAR(50) NOT NULL,
    desk_identifier VARCHAR(50) NOT NULL,
    FOREIGN KEY (office_id) REFERENCES offices(office_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Таблиця видачі обладнання (зв'язок працівників, робочих місць і техніки)
-- return_date IS NULL означає, що техніка зараз у працівника
CREATE TABLE equipment_assignments (
    assignment_id INT AUTO_INCREMENT PRIMARY KEY,
    item_id INT NOT NULL,
    employee_id INT NOT NULL,
    workplace_id INT DEFAULT NULL,
    assigned_date DATE NOT NULL,
    return_date DATE DEFAULT NULL,
    FOREIGN KEY (item_id) REFERENCES hardware_items(item_id),
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
    FOREIGN KEY (workplace_id) REFERENCES workplaces(workplace_id)
) ENGINE=InnoDB;

-- Додаткові індекси
CREATE INDEX idx_employee_last_name ON employees(last_name);
CREATE INDEX idx_hardware_status ON hardware_items(status);
CREATE INDEX idx_assignments_dates ON equipment_assignments(assigned_date, return_date);


INSERT INTO offices (city, address) VALUES
('Київ',   'вул. Хрещатик, 15'),
('Львів',  'вул. Наукова, 35'),
('Харків', 'пл. Свободи, 5');

INSERT INTO departments (department_name, office_id) VALUES
('Розробка ПЗ',   1),
('QA Automation', 1),
('DevOps Team',   2),
('UI/UX Design',  3),
('Management',    2);

INSERT INTO employees (first_name, last_name, email, job_title, department_id) VALUES
('Олександр', 'Петренко',  'o.petrenko@company.com',  'Senior Developer',     1),
('Марія',     'Коваленко', 'm.kovalenko@company.com', 'Junior Developer',     1),
('Іван',      'Шевченко',  'i.shevchenko@company.com','QA Engineer',          2),
('Софія',     'Мельник',   's.melnyk@company.com',    'DevOps Engineer',      3),
('Андрій',    'Бойко',     'a.boyko@company.com',     'UI/UX Designer',       4),
('Юлія',      'Ткаченко',  'y.tkachenko@company.com', 'Project Manager',      5),
('Павло',     'Гриценко',  'p.hrytsenko@company.com', 'Team Lead',            1),
('Наталія',   'Лисенко',   'n.lysenko@company.com',   'Senior Developer',     1),
('Віктор',    'Кравченко', 'v.kravchenko@company.com','QA Engineer',          2),
('Тетяна',    'Мороз',     't.moroz@company.com',     'System Administrator', 3);

INSERT INTO equipment_types (type_name) VALUES
('Ноутбук'), ('Монітор'), ('Принтер'), ('Роутер'), ('IP-телефон'),
('Настільний ПК'), ('Точка доступу');

INSERT INTO manufacturers (manufacturer_name) VALUES
('Apple'), ('Dell'), ('HP'), ('Cisco'), ('Yealink'), ('Lenovo'), ('Ubiquiti');

INSERT INTO equipment_models (model_name, type_id, manufacturer_id) VALUES
('MacBook Pro 16',     1, 1),   -- 1
('Latitude 5520',      1, 2),   -- 2
('UltraSharp U2722D',  2, 2),   -- 3
('LaserJet Pro M404n', 3, 3),   -- 4
('Catalyst 9200',      4, 4),   -- 5
('SIP-T54W',           5, 5),   -- 6
('ThinkPad T14',       1, 6),   -- 7
('EliteBook 840 G9',   1, 3),   -- 8
('MacBook Air M2',     1, 1),   -- 9
('OptiPlex 7010',      6, 2),   -- 10
('UniFi U6-Pro',       7, 7);   -- 11

INSERT INTO hardware_items (serial_number, inventory_number, model_id, status, purchase_date) VALUES
('C02G901NMD6R', 'INV-0001', 1,  'In Use',    '2024-01-15'),
('DL-5520-441',  'INV-0002', 2,  'In Use',    '2023-05-10'),
('DL-5520-498',  'INV-0003', 2,  'Available', '2023-05-10'),
('US-2722-101',  'INV-0004', 3,  'In Use',    '2023-08-20'),
('US-2722-102',  'INV-0005', 3,  'In Use',    '2023-08-20'),
('HP-M404-099',  'INV-0006', 4,  'In Use',    '2022-11-12'),
('CS-9200-777',  'INV-0007', 5,  'In Use',    '2024-02-01'),
('YL-T54W-333',  'INV-0008', 6,  'In Use',    '2024-03-10'),
-- нові одиниці техніки (item_id 9-20)
('LN-T14-001',   'INV-0009', 7,  'In Use',    '2023-09-12'),
('HP-840-002',   'INV-0010', 8,  'In Use',    '2023-11-03'),
('AP-MBA-003',   'INV-0011', 9,  'In Use',    '2024-04-18'),
('LN-T14-004',   'INV-0012', 7,  'In Use',    '2022-12-05'),
('DL-OPT-005',   'INV-0013', 10, 'In Use',    '2023-03-21'),
('UB-U6P-006',   'INV-0014', 11, 'In Use',    '2023-06-30'),
('US-2722-103',  'INV-0015', 3,  'In Use',    '2024-05-02'),
('HP-840-007',   'INV-0016', 8,  'In Use',    '2022-07-14'),
('US-2722-104',  'INV-0017', 3,  'In Use',    '2023-09-01'),
('YL-T54W-334',  'INV-0018', 6,  'In Use',    '2023-12-12'),
('US-2722-105',  'INV-0019', 3,  'In Use',    '2023-10-25'),
('YL-T54W-335',  'INV-0020', 6,  'In Use',    '2024-04-02');

-- Конфігурації мають тільки комп'ютери (ноутбуки: 1,2,3,9,10,11,12,16; ПК: 13)
INSERT INTO computer_configurations (item_id, cpu, cpu_ghz, cpu_cores, ram_gb, storage_gb, os) VALUES
(1,  'Apple M1 Max',          3.2, 10, 32, 1024, 'macOS Sonoma'),
(2,  'Intel Core i7-1185G7',  3.0,  4, 16,  512, 'Windows 11 Pro'),
(3,  'Intel Core i7-1185G7',  3.0,  4, 16,  512, 'Windows 11 Pro'),
(9,  'Intel Core i5-1235U',   3.3, 10, 16,  512, 'Windows 11 Pro'),
(10, 'Intel Core i7-1260P',   3.4, 12, 32, 1024, 'Windows 11 Pro'),
(11, 'Apple M2',              3.5,  8,  8,  256, 'macOS Sonoma'),
(12, 'Intel Core i3-1115G4',  3.0,  2,  8,  256, 'Windows 11 Pro'),
(13, 'Intel Core i7-12700',   3.6, 12, 32, 1024, 'Windows 11 Pro'),
(16, 'Intel Core i5-1135G7',  2.4,  4,  8,  256, 'Windows 10 Pro');

INSERT INTO workplaces (office_id, room_number, desk_identifier) VALUES
(1, 'Кімната 402', 'Стіл №12'),   -- 1
(1, 'Кімната 402', 'Стіл №13'),   -- 2
(2, 'Кімната 201', 'Стіл №05'),   -- 3
(2, 'Кімната 203', 'Стіл №01'),   -- 4
(3, 'Кімната 101', 'Стіл №03'),   -- 5
(3, 'Кімната 105', 'Стіл №07'),   -- 6
(1, 'Кімната 405', 'Стіл №02'),   -- 7
(1, 'Кімната 410', 'Стіл №04'),   -- 8
(2, 'Кімната 210', 'Стіл №09');   -- 9

-- Видача техніки. Рядок з return_date - техніка повернута (зараз не видана).
INSERT INTO equipment_assignments (item_id, employee_id, workplace_id, assigned_date, return_date) VALUES
(1,  1, 1, '2024-02-01', NULL),          -- Петренко: ноутбук
(4,  1, 1, '2024-02-01', NULL),          -- Петренко: монітор 1
(5,  1, 1, '2024-02-01', NULL),          -- Петренко: монітор 2
(2,  2, 2, '2023-06-01', NULL),          -- Коваленко: ноутбук
(8,  3, 3, '2024-03-15', NULL),          -- Шевченко: IP-телефон
(15, 1, 5, '2024-05-10', NULL),          -- Петренко: монітор у ХАРКОВІ (друге робоче місце)
(9,  7, 7, '2023-09-20', NULL),          -- Гриценко: ноутбук
(17, 7, 7, '2023-09-20', NULL),          -- Гриценко: монітор
(18, 7, 4, '2024-01-10', NULL),          -- Гриценко: IP-телефон у ЛЬВОВІ (друге робоче місце)
(10, 8, 8, '2023-11-10', NULL),          -- Лисенко: ноутбук
(19, 8, 8, '2023-11-10', NULL),          -- Лисенко: монітор
(12, 3, 3, '2024-01-20', NULL),          -- Шевченко: ноутбук
(11, 4, 9, '2024-04-25', NULL),          -- Мельник: ноутбук
(13, 4, 9, '2023-04-01', NULL),          -- Мельник: настільний ПК
(20, 4, 9, '2024-04-25', NULL),          -- Мельник: IP-телефон
(16, 2, 2, '2023-08-01', NULL),          -- Коваленко: другий ноутбук
(12, 9, 6, '2023-01-10', '2023-12-20');  -- Кравченко: ноутбук БУЛО видано і ПОВЕРНУТО

-- Перевірка: кількість рядків у таблицях
SELECT 'offices' AS tbl, COUNT(*) AS rows_cnt FROM offices
UNION ALL SELECT 'departments',            COUNT(*) FROM departments
UNION ALL SELECT 'employees',              COUNT(*) FROM employees
UNION ALL SELECT 'equipment_types',        COUNT(*) FROM equipment_types
UNION ALL SELECT 'manufacturers',          COUNT(*) FROM manufacturers
UNION ALL SELECT 'equipment_models',       COUNT(*) FROM equipment_models
UNION ALL SELECT 'hardware_items',         COUNT(*) FROM hardware_items
UNION ALL SELECT 'computer_configurations',COUNT(*) FROM computer_configurations
UNION ALL SELECT 'workplaces',             COUNT(*) FROM workplaces
UNION ALL SELECT 'equipment_assignments',  COUNT(*) FROM equipment_assignments;