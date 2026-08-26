-- # Write your MySQL query statement below
-- select user_id,
-- concat(
--     upper(left(name,1)),
--     lower(substring(name,2))
-- ) as name from users;
SELECT
    user_id,
    CONCAT(
        UPPER(LEFT(name, 1)),
        LOWER(SUBSTRING(name, 2))
    ) AS name
FROM Users
ORDER BY user_id;