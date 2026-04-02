{{config(
    materialized = 'table'
)}}

select *
from {{source('public','fact_sales')}}