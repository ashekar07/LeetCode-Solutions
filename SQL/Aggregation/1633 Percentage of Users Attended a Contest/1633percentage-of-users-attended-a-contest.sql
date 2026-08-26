-- # Write your MySQL query statement below
-- select r.contest_id, round(COUNT( r.user_id) * 100.0 /
--         (SELECT COUNT(*) FROM users),
--         2
--     ) AS percentage
-- from register r left join users u on r.user_id=u.user_id
-- group by r.contest_id order by percentage desc,r.contest_id

SELECT 
    contest_id,
    ROUND(
        COUNT(user_id) * 100.0 /
        (SELECT COUNT(*) FROM users),
        2
    ) AS percentage
FROM register
GROUP BY contest_id
ORDER BY percentage DESC, contest_id;