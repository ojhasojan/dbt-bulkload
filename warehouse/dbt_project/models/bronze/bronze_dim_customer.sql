{{config(
    materialized = 'table'
)}}

select *
from {{source('public','dim_customer')}}