-- Is a drug's spend driven by how much is dispensed, or by what a fill costs?
-- Both axes are relative to the median drug, so the quadrants read without
-- knowing the units.
CREATE OR REPLACE TABLE price_volume AS
WITH base AS (
    SELECT
        brand,
        generic,
        cost,
        fills,
        cost_per_fill,
        median(cost_per_fill) OVER () AS median_cost_per_fill,
        median(fills) OVER ()         AS median_fills
    FROM drug_spend
    WHERE fills > 0 AND cost_per_fill IS NOT NULL
)
SELECT
    *,
    cost_per_fill / median_cost_per_fill AS price_multiple,
    fills / median_fills                 AS volume_multiple,
    CASE
        WHEN cost_per_fill > median_cost_per_fill AND fills > median_fills THEN 'high price, high volume'
        WHEN cost_per_fill > median_cost_per_fill THEN 'high price, low volume'
        WHEN fills > median_fills THEN 'low price, high volume'
        ELSE 'low price, low volume'
    END AS quadrant
FROM base;
