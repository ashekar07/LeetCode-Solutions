# Write your MySQL query statement below
-- 
-- select max(num) as num from(
--     select num from mynumbers group by num having count(*)=1
-- )t;
with t as(
    select num
    from mynumbers
    group by num
    having count(*) = 1)
select ifnull(max(num), null) as num
from t