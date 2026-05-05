-- Це проста модель dbt
with source_data as (
    select 1 as id, 'Apple' as product, 50 as sales
    union all
    select 2 as id, 'Banana' as product, 30 as sales
    union all
    select 3 as id, 'Orange' as product, 45 as sales
)

select *
from source_data