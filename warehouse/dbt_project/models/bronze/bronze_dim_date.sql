{{config(
materialized = 'table'
)
}}

select * FROM {{source ('public', 'dim_date' )}}