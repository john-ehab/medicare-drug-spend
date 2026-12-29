-- Medicare Part D, 2023: one row per drug per geography with claims, 30-day
-- fills and total drug cost. Cost is what the plan and the beneficiary paid
-- together, not a list price.
--
-- CMS suppresses some cells. Where Tot_Benes is null the beneficiary count is
-- suppressed but the cost and claims are real, so the row stays: dropping it
-- would understate the drug.

CREATE OR REPLACE VIEW raw AS
SELECT
    Prscrbr_Geo_Lvl AS geo_level,
    CAST(Prscrbr_Geo_Cd AS VARCHAR) AS geo_code,
    Prscrbr_Geo_Desc AS geo_name,
    Brnd_Name AS brand,
    Gnrc_Name AS generic,
    CAST(Tot_Prscrbrs AS BIGINT) AS prescribers,
    CAST(Tot_Clms AS BIGINT) AS claims,
    CAST(Tot_30day_Fills AS DOUBLE) AS fills,
    CAST(Tot_Drug_Cst AS DOUBLE) AS cost,
    CAST(Tot_Benes AS DOUBLE) AS beneficiaries,
    CAST(LIS_Bene_Cst_Shr AS DOUBLE) AS lis_cost_share,
    CAST(NonLIS_Bene_Cst_Shr AS DOUBLE) AS non_lis_cost_share,
    Opioid_Drug_Flag = 'Y' AS is_opioid,
    Antbtc_Drug_Flag = 'Y' AS is_antibiotic,
    Antpsyct_Drug_Flag = 'Y' AS is_antipsychotic
FROM read_csv('data/raw/partd_geo23.csv', header = true, auto_detect = true);

CREATE OR REPLACE VIEW national AS SELECT * FROM raw WHERE geo_level = 'National';
CREATE OR REPLACE VIEW states AS SELECT * FROM raw WHERE geo_level = 'State';
