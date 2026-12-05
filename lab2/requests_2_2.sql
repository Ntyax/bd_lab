USE it_equipment_inventory;

-- запит 1
SELECT CONCAT(e.last_name, ' ', e.first_name) AS employee,
       d.department_name,
       h.inventory_number,
       mf.manufacturer_name,
       em.model_name,
       cc.ram_gb
FROM equipment_assignments ea
JOIN employees              e  ON e.employee_id      = ea.employee_id
JOIN departments            d  ON d.department_id    = e.department_id
JOIN hardware_items         h  ON h.item_id          = ea.item_id
JOIN equipment_models       em ON em.model_id        = h.model_id
JOIN equipment_types        t  ON t.type_id          = em.type_id
JOIN manufacturers          mf ON mf.manufacturer_id = em.manufacturer_id
JOIN computer_configurations cc ON cc.item_id        = h.item_id
WHERE t.type_name = 'Ноутбук'
  AND d.department_name = 'Розробка ПЗ'
  AND cc.ram_gb >= 16                 -- "не менше 16" означає >= 16
  AND ea.return_date IS NULL          -- техніка зараз у працівника
ORDER BY employee;

-- запит 2
SELECT AVG(x.device_count) AS avg_devices_per_employee
FROM (
    SELECT e.employee_id,
           COUNT(ea.assignment_id) AS device_count
    FROM employees e
    LEFT JOIN equipment_assignments ea
           ON ea.employee_id = e.employee_id
          AND ea.return_date IS NULL
    GROUP BY e.employee_id
) AS x;

-- запит 3
SELECT CONCAT(e.last_name, ' ', e.first_name) AS employee,
       COUNT(ea.assignment_id) AS devices_count
FROM employees e
JOIN equipment_assignments ea ON ea.employee_id = e.employee_id
WHERE ea.return_date IS NULL
GROUP BY e.employee_id, e.last_name, e.first_name
HAVING COUNT(ea.assignment_id) > 2
ORDER BY devices_count DESC, employee;

-- запит 4
SELECT CONCAT(e.last_name, ' ', e.first_name) AS employee,
       GROUP_CONCAT(DISTINCT CONCAT(o.city, ' (', o.address, ')')
                    ORDER BY o.city SEPARATOR '; ')            AS offices,
       e.job_title                                             AS position,
       GROUP_CONCAT(DISTINCT CONCAT(t.type_name, ' ', mf.manufacturer_name, ' ',
                                    em.model_name, ' [', h.inventory_number, ']')
                    ORDER BY h.inventory_number SEPARATOR '; ') AS equipment
FROM employees e
JOIN equipment_assignments ea ON ea.employee_id      = e.employee_id
                             AND ea.return_date IS NULL
JOIN workplaces            w  ON w.workplace_id      = ea.workplace_id
JOIN offices               o  ON o.office_id         = w.office_id
JOIN hardware_items        h  ON h.item_id           = ea.item_id
JOIN equipment_models      em ON em.model_id         = h.model_id
JOIN equipment_types       t  ON t.type_id           = em.type_id
JOIN manufacturers         mf ON mf.manufacturer_id  = em.manufacturer_id
GROUP BY e.employee_id, e.last_name, e.first_name, e.job_title
HAVING COUNT(DISTINCT w.office_id) > 1;     -- робочі місця більш ніж в одному офісі

-- запит 5
SELECT DISTINCT
       CONCAT(e.last_name, ' ', e.first_name) AS employee,
       em.model_name,
       cc.cpu,
       cc.cpu_ghz,
       cc.ram_gb
FROM equipment_assignments ea
JOIN employees               e  ON e.employee_id = ea.employee_id
JOIN hardware_items          h  ON h.item_id     = ea.item_id
JOIN equipment_models        em ON em.model_id   = h.model_id
JOIN equipment_types         t  ON t.type_id     = em.type_id
JOIN computer_configurations cc ON cc.item_id    = h.item_id
WHERE t.type_name = 'Ноутбук'
  AND ea.return_date IS NULL
  AND (
        cc.ram_gb > (SELECT AVG(c2.ram_gb)
                     FROM computer_configurations c2
                     JOIN hardware_items   h2 ON h2.item_id   = c2.item_id
                     JOIN equipment_models m2 ON m2.model_id  = h2.model_id
                     JOIN equipment_types  t2 ON t2.type_id   = m2.type_id
                     WHERE t2.type_name = 'Ноутбук')
     OR cc.cpu_ghz > (SELECT AVG(c3.cpu_ghz)
                      FROM computer_configurations c3
                      JOIN hardware_items   h3 ON h3.item_id  = c3.item_id
                      JOIN equipment_models m3 ON m3.model_id = h3.model_id
                      JOIN equipment_types  t3 ON t3.type_id  = m3.type_id
                      WHERE t3.type_name = 'Ноутбук')
      )
ORDER BY employee;