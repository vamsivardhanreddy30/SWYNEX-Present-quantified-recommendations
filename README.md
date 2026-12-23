# SWYNEX Task 04 - Quantified Recommendations

## Objective
Rank three retail margin improvement scenarios.

## Tools
- Python 3.12
- Pandas
- Microsoft PowerPoint
- VS Code

## Baseline
- Net sales: 699,180.00
- Gross profit: 244,662.88
- Gross margin: 34.99%
- Valid transactions: 483

## Ranked Recommendations
1. Home price increase of 1%: estimated gain 1,904.50
2. Electronics cost reduction of 1.5%: estimated gain 1,746.60
3. Accessories return prevention of 10%: estimated gain 670.59

## Workflow
1. Load and clean synthetic retail data.
2. Calculate category sales and gross profit.
3. Estimate scenario impacts.
4. Rank scenarios by gross profit gain.
5. Prepare the decision memo and presentation.
6. Run validation tests.

## Setup
    python -m venv .venv
    ./.venv/Scripts/python.exe -m pip install pandas

## Run
    ./.venv/Scripts/python.exe analysis.py
    ./.venv/Scripts/python.exe validation.py

## Validation
Results are saved in validation-results.csv.

## Limitations
- Data is synthetic.
- Estimates cover January–May 2026.
- Currency is unspecified.
- Implementation costs are excluded.
- Pricing assumes stable sales volume.
- Return prevention assumes recovered product margin.
