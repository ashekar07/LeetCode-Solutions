# Write your MySQL query statement below
select cr.id from weather cr join weather prev on cr.recorddate=date_add(prev.recorddate,interval 1 day) where cr.temperature >prev.temperature