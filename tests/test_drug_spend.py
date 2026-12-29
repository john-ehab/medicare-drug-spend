"""Invariants for the Part D spend analysis."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "outputs" / "csv"


@pytest.fixture(scope="session", autouse=True)
def pipeline():
    subprocess.run([sys.executable, "src/run_sql.py"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, "src/charts.py"], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)


def test_drug_table_reconciles_to_the_headline():
    kpi = pd.read_csv(CSV / "kpi_summary.csv").iloc[0]
    drugs = pd.read_csv(CSV / "drug_spend.csv")
    assert drugs.cost.sum() == pytest.approx(kpi.total_cost, rel=1e-9)
    assert drugs.claims.sum() == pytest.approx(kpi.claims, rel=1e-6)
    assert (drugs.cost > 0).all()


def test_concentration_curve_reaches_one():
    drugs = pd.read_csv(CSV / "drug_spend.csv")
    assert drugs.cumulative_share.iloc[-1] == pytest.approx(1.0, abs=1e-6)
    assert drugs.cumulative_share.is_monotonic_increasing
    assert drugs.share_of_spend.sum() == pytest.approx(1.0, rel=1e-9)


def test_cost_per_fill_is_positive_and_bounded():
    drugs = pd.read_csv(CSV / "drug_spend.csv")
    priced = drugs.dropna(subset=["cost_per_fill"])
    assert (priced.cost_per_fill > 0).all()
    # A single 30-day fill above $1m would mean a unit error somewhere.
    assert priced.cost_per_fill.max() < 1_000_000


def test_quadrants_partition_the_drugs():
    pv = pd.read_csv(CSV / "price_volume.csv")
    drugs = pd.read_csv(CSV / "drug_spend.csv")
    assert pv.quadrant.notna().all()
    assert len(pv) <= len(drugs)
    assert pv.cost.sum() <= drugs.cost.sum() + 1


def test_states_cover_the_country_and_index_is_sane():
    states = pd.read_csv(CSV / "state_spend.csv")
    named = states.dropna(subset=["geo_name"])
    assert len(named) >= 50
    assert (named.cost > 0).all()
    assert named.index_vs_national.between(0, 5).all()
    assert named.beneficiaries.sum() > 0


def test_every_state_has_a_top_drug():
    top = pd.read_csv(CSV / "state_top_drug.csv")
    states = pd.read_csv(CSV / "state_spend.csv")
    assert top.geo_name.is_unique
    # One geography in the file has no name; it still gets a top drug.
    assert len(top) == len(states)
