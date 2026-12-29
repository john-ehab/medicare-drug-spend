CREATE OR REPLACE TABLE kpi_summary AS
SELECT
    SUM(cost)                               AS total_cost,
    SUM(claims)                             AS claims,
    SUM(fills)                              AS fills,
    COUNT(DISTINCT brand || '|' || generic) AS drugs,
    SUM(cost) / SUM(claims)                 AS cost_per_claim,
    SUM(cost) / SUM(fills)                  AS cost_per_fill,
    SUM(CASE WHEN lower(brand) = lower(generic) THEN cost ELSE 0 END) / SUM(cost) AS generic_named_cost_share,
    SUM(CASE WHEN is_opioid THEN cost ELSE 0 END) / SUM(cost) AS opioid_cost_share
FROM national;

-- Concentration by drug. The unit is the brand and generic pair, because one
-- generic can be sold under several brand names.
CREATE OR REPLACE TABLE drug_spend AS
WITH per_drug AS (
    SELECT
        brand,
        generic,
        bool_or(lower(brand) = lower(generic)) AS generic_named,
        bool_or(is_opioid)                     AS opioid,
        bool_or(is_antibiotic)                 AS antibiotic,
        bool_or(is_antipsychotic)              AS antipsychotic,
        SUM(claims)                            AS claims,
        SUM(fills)                             AS fills,
        SUM(cost)                              AS cost,
        SUM(beneficiaries)                     AS beneficiaries
    FROM national
    GROUP BY brand, generic
)
SELECT
    *,
    cost / NULLIF(fills, 0) AS cost_per_fill,
    cost / NULLIF(claims, 0) AS cost_per_claim,
    cost / NULLIF(beneficiaries, 0) AS cost_per_beneficiary,
    cost / SUM(cost) OVER () AS share_of_spend,
    SUM(cost) OVER (ORDER BY cost DESC, brand, generic
                    ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
        / SUM(cost) OVER () AS cumulative_share
FROM per_drug
ORDER BY cost DESC;
