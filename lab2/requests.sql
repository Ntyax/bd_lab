-- запит 1
USE computer_firm;

SELECT PC.model, PC.speed, PC.hd
FROM PC
JOIN Product ON Product.model = PC.model     -- з'єднуємо, щоб дізнатись виробника
WHERE Product.maker = 'A'
  AND PC.hd IN (10, 20)                      -- hd дорівнює 10 АБО 20
ORDER BY PC.speed ASC;                       -- за зростанням швидкості

-- запит 2
USE recycling;

SELECT *
FROM Outcome_o
WHERE DAY(`date`) = 14;                      -- DAY() повертає число місяця

-- запит 3
USE computer_firm;

SELECT DISTINCT Product.maker               -- DISTINCT прибирає повтори
FROM Product
JOIN PC ON PC.model = Product.model
WHERE PC.speed >= 600;                       -- "не менше" означає >=

-- запит 4
USE computer_firm;

SELECT DISTINCT maker
FROM Product
WHERE type = 'PC'
  AND model NOT IN (SELECT model FROM PC);   -- моделі, яких нема в PC

-- запит 5
USE computer_firm;

SELECT DISTINCT p1.maker
FROM Product p1
WHERE p1.type = 'PC'
  AND NOT EXISTS (
        SELECT 1
        FROM Product p2
        WHERE p2.maker = p1.maker
          AND p2.type  = 'PC'
          AND NOT EXISTS (SELECT 1 FROM PC WHERE PC.model = p2.model)
  );

-- запит 6
USE ships;

SELECT CONCAT('name: ',     name)     AS name,       -- CONCAT склеює рядки
       CONCAT('class: ',    class)    AS class,
       CONCAT('launched: ', launched) AS launched
FROM Ships;

-- запит 7
USE computer_firm;

SELECT p.maker
FROM Product p
LEFT JOIN PC ON PC.model = p.model           -- LEFT JOIN: залишає і ті моделі, яких нема в PC
WHERE p.type = 'PC'
GROUP BY p.maker
HAVING COUNT(DISTINCT p.model) > COUNT(DISTINCT PC.model);

-- запит 8
USE ships;

SELECT t.ship, t.country
FROM (
    SELECT o.ship,
           COALESCE(
               (SELECT c.country FROM Classes c WHERE c.class = o.ship),
               (SELECT c.country FROM Classes c
                  JOIN Ships s ON s.class = c.class
                 WHERE s.name = o.ship)
           ) AS country                       -- COALESCE бере перше значення, що не NULL
    FROM Outcomes o
    WHERE o.result = 'sunk'
) AS t
WHERE t.country IS NOT NULL;                  -- перевірка на NULL

-- запит 9
USE computer_firm;

SELECT DISTINCT
       p.maker,
       CASE
           WHEN EXISTS (SELECT 1 FROM Product x
                         WHERE x.maker = p.maker AND x.type = 'PC')
           THEN CONCAT('yes(',
                       (SELECT COUNT(*) FROM PC
                         WHERE PC.model IN (SELECT y.model FROM Product y
                                             WHERE y.maker = p.maker
                                               AND y.type = 'PC')),
                       ')')
           ELSE 'no'
       END AS pc
FROM Product p
ORDER BY p.maker;

-- запит 10
USE computer_firm;

SELECT 'PC' AS type, model, MAX(price) AS max_price
FROM PC
GROUP BY model
UNION
SELECT 'Laptop', model, MAX(price)
FROM Laptop
GROUP BY model
UNION
SELECT 'Printer', model, MAX(price)
FROM Printer
GROUP BY model;