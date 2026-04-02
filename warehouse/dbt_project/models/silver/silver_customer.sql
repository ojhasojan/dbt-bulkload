select
    customer_sk,

    trim(first_name) as first_name,
    trim(last_name) as last_name,

    lower(email) as email,

    -- remove spaces in phone
    replace(phone, ' ', '') as phone,

    upper(loyalty_tier) as loyalty_tier,

    signup_date::date as signup_date,

    -- derived column
    current_date - signup_date::date as days_as_customer

from {{ ref('bronze_dim_customer') }}