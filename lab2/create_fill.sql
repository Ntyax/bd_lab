
DROP DATABASE IF EXISTS computer_firm;
CREATE DATABASE computer_firm CHARACTER SET utf8mb4;
USE computer_firm;

-- Product: виробник, модель, тип продукції
-- номери моделей унікальні
CREATE TABLE Product (
    maker VARCHAR(10) NOT NULL,
    model VARCHAR(50) NOT NULL,
    type  VARCHAR(50) NOT NULL,
    PRIMARY KEY (model)
);

-- (code - унікальний код)
-- FOREIGN KEY модель у PC має існувати в Product
CREATE TABLE PC (
    code  INT          NOT NULL,
    model VARCHAR(50)  NOT NULL,
    speed SMALLINT     NOT NULL,   -- швидкість процесора, МГц
    ram   SMALLINT     NOT NULL,   -- оперативна пам'ять, Мб
    hd    REAL         NOT NULL,   -- розмір диска, Гб
    cd    VARCHAR(10)  NOT NULL,   -- швидкість CD-приводу, напр. '12x'
    price DECIMAL(10,2),           -- ціна (в оригіналі тип money)
    PRIMARY KEY (code),
    FOREIGN KEY (model) REFERENCES Product (model)
);

-- Laptop: те саме, що PC, але замість cd є screen (дюйми)
CREATE TABLE Laptop (
    code   INT          NOT NULL,
    model  VARCHAR(50)  NOT NULL,
    speed  SMALLINT     NOT NULL,
    ram    SMALLINT     NOT NULL,
    hd     REAL         NOT NULL,
    price  DECIMAL(10,2),
    screen TINYINT      NOT NULL,
    PRIMARY KEY (code),
    FOREIGN KEY (model) REFERENCES Product (model)
);

-- Printer: color ('y' - кольоровий), type (Laser/Jet/Matrix)
CREATE TABLE Printer (
    code  INT          NOT NULL,
    model VARCHAR(50)  NOT NULL,
    color CHAR(1)      NOT NULL,
    type  VARCHAR(10)  NOT NULL,
    price DECIMAL(10,2),
    PRIMARY KEY (code),
    FOREIGN KEY (model) REFERENCES Product (model)
);

INSERT INTO Product (maker, model, type) VALUES
('B', '1121', 'PC'),
('A', '1232', 'PC'),
('A', '1233', 'PC'),
('E', '1260', 'PC'),
('A', '1276', 'Printer'),
('D', '1288', 'Printer'),
('A', '1298', 'Laptop'),
('C', '1321', 'Laptop'),
('A', '1401', 'Printer'),
('A', '1408', 'Printer'),
('D', '1433', 'Printer'),
('E', '1434', 'Printer'),
('B', '1750', 'Laptop'),
('A', '1752', 'Laptop'),
('E', '2111', 'PC'),
('E', '2112', 'PC');

INSERT INTO PC (code, model, speed, ram, hd, cd, price) VALUES
(1,  '1232', 500,  64,  5, '12x', 600.00),
(2,  '1121', 750, 128, 14, '40x', 850.00),
(3,  '1233', 500,  64,  5, '12x', 600.00),
(4,  '1121', 600, 128, 14, '40x', 850.00),
(5,  '1121', 600, 128,  8, '40x', 850.00),
(6,  '1233', 750, 128, 20, '50x', 950.00),
(7,  '1232', 500,  32, 10, '12x', 400.00),
(8,  '1232', 450,  64,  8, '24x', 350.00),
(9,  '1232', 450,  32, 10, '24x', 350.00),
(10, '1260', 500,  32, 10, '12x', 350.00),
(11, '1233', 900, 128, 40, '40x', 980.00);

INSERT INTO Laptop (code, model, speed, ram, hd, price, screen) VALUES
(1, '1298', 350,  32,  4,  700.00, 11),
(2, '1321', 500,  64,  8,  970.00, 12),
(3, '1750', 750, 128, 12, 1200.00, 14),
(4, '1298', 600,  64, 10, 1050.00, 15),
(5, '1752', 750, 128, 10, 1150.00, 14),
(6, '1298', 450,  64, 10,  950.00, 12);

INSERT INTO Printer (code, model, color, type, price) VALUES
(1, '1276', 'n', 'Laser',  400.00),
(2, '1433', 'y', 'Jet',    270.00),
(3, '1434', 'y', 'Jet',    290.00),
(4, '1401', 'n', 'Matrix', 150.00),
(5, '1408', 'n', 'Matrix', 270.00),
(6, '1288', 'n', 'Laser',  400.00);


DROP DATABASE IF EXISTS recycling;
CREATE DATABASE recycling CHARACTER SET utf8mb4;
USE recycling;

-- прихід і розхід грошей (може бути кілька разів на день)
CREATE TABLE Income (
    code   INT           NOT NULL,
    point  TINYINT       NOT NULL,
    `date` DATETIME      NOT NULL,
    inc    DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (code)
);

CREATE TABLE Outcome (
    code   INT           NOT NULL,
    point  TINYINT       NOT NULL,
    `date` DATETIME      NOT NULL,
    `out`  DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (code)
);

-- Income_o  Outcome_o: не частіше одного разу на день на пункті
-- Первинний ключ складається з двох стовпців: (point, date)
CREATE TABLE Income_o (
    point  TINYINT       NOT NULL,
    `date` DATETIME      NOT NULL,
    inc    DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (point, `date`)
);

CREATE TABLE Outcome_o (
    point  TINYINT       NOT NULL,
    `date` DATETIME      NOT NULL,
    `out`  DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (point, `date`)
);

INSERT INTO Income (code, point, `date`, inc) VALUES
(1,  1, '2001-03-22 00:00:00', 15000.00),
(2,  1, '2001-03-23 00:00:00', 15000.00),
(3,  1, '2001-03-24 00:00:00',  3600.00),
(4,  2, '2001-03-22 00:00:00', 10000.00),
(5,  2, '2001-03-24 00:00:00',  1500.00),
(6,  1, '2001-04-13 00:00:00',  5000.00),
(7,  1, '2001-05-11 00:00:00',  4500.00),
(8,  1, '2001-03-22 00:00:00', 15000.00),
(9,  2, '2001-03-24 00:00:00',  1500.00),
(10, 1, '2001-04-13 00:00:00',  5000.00),
(11, 1, '2001-03-24 00:00:00',  3400.00),
(12, 3, '2001-09-13 00:00:00',  1350.00),
(13, 3, '2001-09-13 00:00:00',  1750.00);

INSERT INTO Outcome (code, point, `date`, `out`) VALUES
(1,  1, '2001-03-14 00:00:00', 15348.00),
(2,  1, '2001-03-24 00:00:00',  3663.00),
(3,  1, '2001-03-26 00:00:00',  1221.00),
(4,  1, '2001-03-28 00:00:00',  2075.00),
(5,  1, '2001-03-29 00:00:00',  2004.00),
(6,  1, '2001-04-11 00:00:00',  3195.04),
(7,  1, '2001-04-13 00:00:00',  4490.00),
(8,  1, '2001-04-27 00:00:00',  3110.00),
(9,  1, '2001-05-11 00:00:00',  2530.00),
(10, 2, '2001-03-22 00:00:00',  1440.00),
(11, 2, '2001-03-29 00:00:00',  7848.00),
(12, 2, '2001-04-02 00:00:00',  2040.00),
(13, 1, '2001-03-24 00:00:00',  3500.00),
(14, 2, '2001-03-22 00:00:00',  1440.00),
(15, 1, '2001-03-29 00:00:00',  2006.00),
(16, 3, '2001-09-13 00:00:00',  1200.00),
(17, 3, '2001-09-13 00:00:00',  1500.00),
(18, 3, '2001-09-14 00:00:00',  1150.00);

INSERT INTO Income_o (point, `date`, inc) VALUES
(1, '2001-03-22 00:00:00', 15000.00),
(1, '2001-03-23 00:00:00', 15000.00),
(1, '2001-03-24 00:00:00',  3400.00),
(1, '2001-04-13 00:00:00',  5000.00),
(1, '2001-05-11 00:00:00',  4500.00),
(2, '2001-03-22 00:00:00', 10000.00),
(2, '2001-03-24 00:00:00',  1500.00),
(3, '2001-09-13 00:00:00', 11500.00),
(3, '2001-10-02 00:00:00', 18000.00);

INSERT INTO Outcome_o (point, `date`, `out`) VALUES
(1, '2001-03-14 00:00:00', 15348.00),
(1, '2001-03-24 00:00:00',  3663.00),
(1, '2001-03-26 00:00:00',  1221.00),
(1, '2001-03-28 00:00:00',  2075.00),
(1, '2001-03-29 00:00:00',  2004.00),
(1, '2001-04-11 00:00:00',  3195.04),
(1, '2001-04-13 00:00:00',  4490.00),
(1, '2001-04-27 00:00:00',  3110.00),
(1, '2001-05-11 00:00:00',  2530.00),
(2, '2001-03-22 00:00:00',  1440.00),
(2, '2001-03-29 00:00:00',  7848.00),
(2, '2001-04-02 00:00:00',  2040.00),
(3, '2001-09-13 00:00:00',  1500.00),
(3, '2001-09-14 00:00:00',  2300.00),
(3, '2002-09-16 00:00:00',  2150.00);


DROP DATABASE IF EXISTS ships;
CREATE DATABASE ships CHARACTER SET utf8mb4;
USE ships;

-- класи кораблів (bb - лінкор, bc - лінійний крейсер)
CREATE TABLE Classes (
    class        VARCHAR(50) NOT NULL,
    type         VARCHAR(2)  NOT NULL,
    country      VARCHAR(20) NOT NULL,
    numGuns      TINYINT,
    bore         REAL,
    displacement INT,
    PRIMARY KEY (class)
);

--  кораблі та роки спуску на воду
CREATE TABLE Ships (
    name     VARCHAR(50) NOT NULL,
    class    VARCHAR(50) NOT NULL,
    launched SMALLINT,
    PRIMARY KEY (name),
    FOREIGN KEY (class) REFERENCES Classes (class)
);

--  битви
CREATE TABLE Battles (
    name   VARCHAR(20) NOT NULL,
    `date` DATETIME    NOT NULL,
    PRIMARY KEY (name)
);

-- Outcomes: результати участі кораблів у битвах.
-- Кораблі тут можуть бути відсутні в Ships, тому FOREIGN KEY на Ships немає.
CREATE TABLE Outcomes (
    ship   VARCHAR(50) NOT NULL,
    battle VARCHAR(20) NOT NULL,
    result VARCHAR(10) NOT NULL,   -- 'sunk', 'damaged', 'OK'
    PRIMARY KEY (ship, battle),
    FOREIGN KEY (battle) REFERENCES Battles (name)
);

INSERT INTO Classes (class, type, country, numGuns, bore, displacement) VALUES
('Bismarck',       'bb', 'Germany',    8, 15, 42000),
('Iowa',           'bb', 'USA',        9, 16, 46000),
('Kongo',          'bc', 'Japan',      8, 14, 32000),
('North Carolina', 'bb', 'USA',       12, 16, 37000),
('Renown',         'bc', 'Gt.Britain', 6, 15, 32000),
('Revenge',        'bb', 'Gt.Britain', 8, 15, 29000),
('Tennessee',      'bb', 'USA',       12, 14, 32000),
('Yamato',         'bb', 'Japan',      9, 18, 65000);

INSERT INTO Ships (name, class, launched) VALUES
('California',      'Tennessee',      1921),
('Haruna',          'Kongo',          1916),
('Hiei',            'Kongo',          1914),
('Iowa',            'Iowa',           1943),
('Kirishima',       'Kongo',          1915),
('Kongo',           'Kongo',          1913),
('Missouri',        'Iowa',           1944),
('Musashi',         'Yamato',         1942),
('New Jersey',      'Iowa',           1943),
('North Carolina',  'North Carolina', 1941),
('Ramillies',       'Revenge',        1917),
('Renown',          'Renown',         1916),
('Repulse',         'Renown',         1916),
('Resolution',      'Renown',         1916),
('Revenge',         'Revenge',        1916),
('Royal Oak',       'Revenge',        1916),
('Royal Sovereign', 'Revenge',        1916),
('South Dakota',    'North Carolina', 1941),
('Tennessee',       'Tennessee',      1920),
('Washington',      'North Carolina', 1941),
('Wisconsin',       'Iowa',           1944),
('Yamato',          'Yamato',         1941);

INSERT INTO Battles (name, `date`) VALUES
('#Cuba62a',       '1962-10-20 00:00:00'),
('#Cuba62b',       '1962-10-25 00:00:00'),
('Guadalcanal',    '1942-11-15 00:00:00'),
('North Atlantic', '1941-05-25 00:00:00'),
('North Cape',     '1943-12-26 00:00:00'),
('Surigao Strait', '1944-10-25 00:00:00');

INSERT INTO Outcomes (ship, battle, result) VALUES
('Bismarck',        'North Atlantic', 'sunk'),
('California',      'Guadalcanal',    'damaged'),
('California',      'Surigao Strait', 'OK'),
('Duke of York',    'North Cape',     'OK'),
('Fuso',            'Surigao Strait', 'sunk'),
('Hood',            'North Atlantic', 'sunk'),
('King George V',   'North Atlantic', 'OK'),
('Kirishima',       'Guadalcanal',    'sunk'),
('Prince of Wales', 'North Atlantic', 'damaged'),
('Rodney',          'North Atlantic', 'OK'),
('Schamhorst',      'North Cape',     'sunk'),
('South Dakota',    'Guadalcanal',    'damaged'),
('Tennessee',       'Surigao Strait', 'OK'),
('Washington',      'Guadalcanal',    'OK'),
('West Virginia',   'Surigao Strait', 'OK'),
('Yamashiro',       'Surigao Strait', 'sunk');

-- Перевірка скільки рядків у кожній таблиці (має бути 16, 11, 6, 6 ...)
SELECT 'computer_firm.Product' AS tbl, COUNT(*) AS rows_cnt FROM computer_firm.Product
UNION ALL SELECT 'computer_firm.PC',      COUNT(*) FROM computer_firm.PC
UNION ALL SELECT 'computer_firm.Laptop',  COUNT(*) FROM computer_firm.Laptop
UNION ALL SELECT 'computer_firm.Printer', COUNT(*) FROM computer_firm.Printer
UNION ALL SELECT 'recycling.Income',      COUNT(*) FROM recycling.Income
UNION ALL SELECT 'recycling.Outcome',     COUNT(*) FROM recycling.Outcome
UNION ALL SELECT 'recycling.Income_o',    COUNT(*) FROM recycling.Income_o
UNION ALL SELECT 'recycling.Outcome_o',   COUNT(*) FROM recycling.Outcome_o
UNION ALL SELECT 'ships.Classes',         COUNT(*) FROM ships.Classes
UNION ALL SELECT 'ships.Ships',           COUNT(*) FROM ships.Ships
UNION ALL SELECT 'ships.Battles',         COUNT(*) FROM ships.Battles
UNION ALL SELECT 'ships.Outcomes',        COUNT(*) FROM ships.Outcomes;