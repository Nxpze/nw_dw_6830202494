-- Q3: ยอดขายของพนักงานแต่ละคน รายปี employee, year, revenue
select
    de.first_name || ' ' || de.last_name as employee,
    dd.year,
    round(sum(f.net_amount), 2) as revenue
from main_warehouse.fact_sales f
join main_warehouse.dim_employee de using (employee_key)
join main_warehouse.dim_date dd on dd.date_key = f.order_date_key
group by 1, 2
order by 1, 2 
