"""Three charts: concentration, the price and volume split, and geography."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "outputs" / "csv"
OUT = ROOT / "outputs"

TEAL, AMBER, GREY, INK = "#1f7a8c", "#d98324", "#9aa5b1", "#1f2d3d"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.edgecolor": "#c9d2da"})


def concentration() -> None:
    d = pd.read_csv(CSV / "drug_spend.csv")
    x = (pd.RangeIndex(1, len(d) + 1) / len(d) * 100).to_numpy()
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.plot(x, d["cumulative_share"] * 100, color=TEAL, lw=2)
    for pct in (1, 10, 25):
        idx = int(len(d) * pct / 100) - 1
        ax.plot([pct, pct], [0, d["cumulative_share"].iloc[idx] * 100], ls=":", color=GREY, lw=1)
        ax.annotate(f"top {pct}% of drugs = {d['cumulative_share'].iloc[idx] * 100:.0f}% of spend",
                    (pct, d["cumulative_share"].iloc[idx] * 100), textcoords="offset points",
                    xytext=(8, -12), fontsize=9)
    ax.set_xlabel("drugs, ranked by total spend (%)")
    ax.set_ylabel("cumulative share of Part D spend (%)")
    ax.set_title("Spend concentration across 3,607 brand and generic pairs", loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_01_concentration.png", dpi=160)
    plt.close(fig)


def top_drugs() -> None:
    d = pd.read_csv(CSV / "drug_spend.csv").dropna(subset=["brand"]).nlargest(12, "cost").iloc[::-1]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(d["brand"], d["cost"] / 1e9, color=TEAL, height=0.65)
    for i, row in enumerate(d.itertuples()):
        ax.text(row.cost / 1e9 + 0.2, i, f"${row.cost_per_fill:,.0f} per 30-day fill", va="center", fontsize=8.5)
    ax.set_xlabel("total Part D spend, USD billions")
    ax.set_title("The twelve costliest drugs, and what one 30-day fill of each costs", loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_02_top_drugs.png", dpi=160)
    plt.close(fig)


def price_volume() -> None:
    d = pd.read_csv(CSV / "price_volume.csv").dropna(subset=["price_multiple", "volume_multiple"])
    colours = {"high price, high volume": AMBER, "high price, low volume": "#b23a48",
               "low price, high volume": TEAL, "low price, low volume": GREY}
    fig, ax = plt.subplots(figsize=(9, 6.5))
    for quadrant, group in d.groupby("quadrant"):
        ax.scatter(group["volume_multiple"], group["price_multiple"], s=12, alpha=0.55,
                   color=colours[quadrant], label=quadrant, linewidths=0)
    # The biggest spenders sit on top of each other at the right edge, so the
    # labels alternate above and below their point.
    offsets = [(6, 6), (6, -14), (6, 6), (6, -14), (6, 6), (6, -14)]
    for row, offset in zip(d.dropna(subset=["brand"]).nlargest(6, "cost").itertuples(), offsets):
        ax.annotate(row.brand, (row.volume_multiple, row.price_multiple), fontsize=8,
                    textcoords="offset points", xytext=offset)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.axhline(1, color=INK, lw=0.8); ax.axvline(1, color=INK, lw=0.8)
    ax.set_xlabel("volume, as a multiple of the median drug's fills")
    ax.set_ylabel("price per 30-day fill, as a multiple of the median")
    ax.legend(frameon=False, fontsize=8.5, loc="upper right")
    ax.set_title("Where spend comes from: price against volume", loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_03_price_volume.png", dpi=160)
    plt.close(fig)


def geography() -> None:
    d = pd.read_csv(CSV / "state_spend.csv").dropna(subset=["index_vs_national", "geo_name"])
    d = d.sort_values("index_vs_national")
    fig, ax = plt.subplots(figsize=(8.5, 8.5))
    colours = [AMBER if v > 1 else TEAL for v in d["index_vs_national"]]
    ax.barh(d["geo_name"], (d["index_vs_national"] - 1) * 100, color=colours, height=0.72)
    ax.axvline(0, color=INK, lw=1)
    ax.set_xlabel("spend per beneficiary against the national rate (%)")
    ax.set_title("Part D spend per beneficiary by state, against the national rate", loc="left")
    ax.tick_params(axis="y", labelsize=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig_04_geography.png", dpi=160)
    plt.close(fig)


def main() -> None:
    concentration(); top_drugs(); price_volume(); geography()
    print("wrote four charts")


if __name__ == "__main__":
    main()
