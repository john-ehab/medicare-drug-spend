# Where Medicare's drug money goes, and whether it is price or volume

Medicare Part D spent 275.8 billion dollars on prescriptions in 2023, across 1.6 billion claims and 2.9 billion 30-day fills. This project asks where that money sits, whether each drug's share is driven by how much of it is dispensed or by what a fill costs, and how the picture changes by state.

Personal project on public data. Not employer data, not client data, and not NPHIES data.

The source is CMS Medicare Part D Prescribers by Geography and Drug, 2023, published at https://data.cms.gov/provider-characteristics/medicare-provider-supply/medicare-part-d-prescribers. It is a US federal public use file, public domain, no data use agreement. It carries one row per drug per geography with claims, 30-day fills, total drug cost, beneficiary counts, low-income cost share, and flags for opioids, antibiotics and antipsychotics. I do not commit it: `data/download_data.py` fetches it and checks a SHA-256.

## What it shows

Spend is more concentrated than I expected. The top 1% of the 3,607 brand and generic pairs carry 45% of all Part D spending, the top 10% carry 86%, and the top 25% carry 97%. That is a steeper curve than the claims data I usually work with, where the top of the distribution is broader.

The twelve costliest drugs are mostly the ones a pharmacist would guess: Eliquis at 18.3 billion, Ozempic at 9.2, Jardiance at 8.8, Trulicity at 7.4, Xarelto at 6.3. What the second number adds is the cost of a 30-day fill: 542 dollars for Eliquis, 950 for Ozempic, 985 for Trulicity, against a median drug at 93 dollars.

Splitting spend into price and volume is the part I find useful. Of the 275.8 billion, 82% sits in drugs that are both above the median price per fill and above the median volume, which is the expensive blockbuster quadrant. Only 2.7% sits in high price, low volume drugs, and 15% in low price, high volume. The low price, low volume corner is 0.02% of spend: 705 drugs that together barely register, which is what a working generic market looks like.

Geography is less dramatic than the headlines suggest. The District of Columbia spends 35% above the national rate per beneficiary, New York 27%, Connecticut 21%. The territories sit far below, American Samoa at 2% of the national rate. Most states fall within ten points either side of the line, which says the variation is about who lives there and which plans operate, not about one state doing something strange.

Opioids are 0.9% of Part D spending, which is worth stating plainly because the number is often assumed to be larger.

## How it is built

Four SQL files, DuckDB, then Python for the charts. The first defines the views and the treatment of suppressed cells: CMS nulls out beneficiary counts on a few rows, and I keep those rows because the cost and claims are real and dropping them would understate the drug.

The concentration table groups by brand and generic name together, because the same generic is sold under several brands and grouping by brand alone splits one drug's spend across rows. The price and volume table expresses both axes as multiples of the median drug, which makes the quadrants readable without knowing the units.

Six tests. They check that the drug table reconciles to the headline total, that the concentration curve reaches exactly one, that cost per fill is positive and below a million dollars, that the quadrants partition the drugs, and that every state has a top drug.

## What this cannot tell you

It has no patient-level data, so nothing here is a statement about appropriateness of therapy, and nothing is risk-adjusted: a state spending more per beneficiary may simply have older or sicker beneficiaries. Cost is total drug cost, plan plus patient, not a list price or a rebate-adjusted net price; rebates are not in this file and they matter a lot for the drugs at the top of the table. The file also suppresses some cells, so beneficiary-based measures are slightly understated. And it is one year, 2023, with no trend.

It is not e-commerce data either, which matters for how this portfolio is read. There is no public dataset of online pharmacy transactions with a usable licence; the retail project carries the basket and purchase behaviour, and this one carries utilisation and spend.

## Running it

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
make all
```

## Provenance

All code written for this project, with the declared dependencies as the only third-party code. The data is named and licensed above and never redistributed.

## Licence

The code in this repository is MIT licensed, copyright John Ehab. See `LICENSE`. That covers my code only: the dataset keeps the licence described above, and the figures and tables in `outputs/` are derived from it.
