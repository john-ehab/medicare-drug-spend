CREATE OR REPLACE TABLE state_spend AS
WITH nat AS (
    SELECT SUM(cost) AS cost, SUM(beneficiaries) AS benes FROM national
),
per_state AS (
    SELECT
        geo_code,
        geo_name,
        SUM(cost)          AS cost,
        SUM(claims)        AS claims,
        SUM(fills)         AS fills,
        SUM(beneficiaries) AS beneficiaries
    FROM states
    GROUP BY geo_code, geo_name
)
SELECT
    s.*,
    s.cost / NULLIF(s.beneficiaries, 0) AS cost_per_beneficiary,
    n.cost / NULLIF(n.benes, 0)         AS national_cost_per_beneficiary,
    (s.cost / NULLIF(s.beneficiaries, 0)) / NULLIF(n.cost / NULLIF(n.benes, 0), 0) AS index_vs_national
FROM per_state s CROSS JOIN nat n
ORDER BY s.cost DESC;

CREATE OR REPLACE TABLE state_top_drug AS
SELECT geo_name, brand, generic, cost, fills
FROM (
    SELECT
        geo_name, brand, generic, SUM(cost) AS cost, SUM(fills) AS fills,
        ROW_NUMBER() OVER (PARTITION BY geo_name ORDER BY SUM(cost) DESC) AS rn
    FROM states
    GROUP BY geo_name, brand, generic
)
WHERE rn = 1
ORDER BY cost DESC;
