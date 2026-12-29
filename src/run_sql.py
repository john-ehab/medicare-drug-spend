"""Runs the SQL stages and exports the tables the charts read."""

import json
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "csv"

STAGES = [
    ("00_schema.sql", []),
    ("10_spend.sql", ["kpi_summary", "drug_spend"]),
    ("20_price_volume.sql", ["price_volume"]),
    ("30_states.sql", ["state_spend", "state_top_drug"]),
]


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    for filename, tables in STAGES:
        con.execute((ROOT / "sql" / filename).read_text())
        for table in tables:
            con.execute(f"COPY {table} TO '{OUT / (table + '.csv')}' (HEADER)")
            print(f"{filename:20s} -> outputs/csv/{table}.csv")
    kpi = con.execute("SELECT * FROM kpi_summary").fetchdf().iloc[0].to_dict()
    (ROOT / "outputs" / "findings.json").write_text(
        json.dumps({k: float(v) for k, v in kpi.items()}, indent=2)
    )
    print(json.dumps({k: round(float(v), 3) for k, v in kpi.items()}, indent=2))


if __name__ == "__main__":
    main()
