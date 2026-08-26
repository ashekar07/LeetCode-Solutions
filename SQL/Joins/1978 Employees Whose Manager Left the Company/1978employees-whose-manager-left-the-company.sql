# Write your MySQL query statement below
SELECT emp.employee_id

FROM Employees emp

LEFT JOIN Employees mng
ON mng.employee_id = emp.manager_id

WHERE emp.salary < 30000
AND emp.manager_id IS NOT NULL
AND mng.employee_id IS NULL order by employee_id;