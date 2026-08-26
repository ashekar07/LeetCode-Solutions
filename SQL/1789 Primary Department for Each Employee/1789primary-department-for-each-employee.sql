# Write your MySQL query statement below
with t as(
    select 
    employee_id,
    department_id,
    primary_flag,
    count(*) over (PARTITION by employee_id) as cnt
    from employee
)
select employee_id,department_id from t
where primary_flag='Y' or cnt=1

-- select employee_id ,department_id 
-- from employee 
-- where primary_flag='Y'
-- union
-- select employee_id , department_id
-- from employee
-- group by employee_id 
-- having count(*)=1