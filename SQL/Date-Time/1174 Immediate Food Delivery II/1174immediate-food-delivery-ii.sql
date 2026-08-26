select round(
    avg(
        case 
        when order_date=customer_pref_delivery_date then 1
        else 0
        end
    )*100,2
) as immediate_percentage
from delivery d
join (
    select customer_id,
    min(order_date) as firstorder
    from delivery
    group by customer_id
) f
on d.customer_id=f.customer_id and d.order_date=f.firstorder;