# potfolio-analyser
Portfolio analysis and Markowitz optimization in Python

## Kør programmet

Kør fra projektets rodmappe (ikke fra `src`):

```bash
python3 -m src.analysis
```

Kræver Python 3.10+ og internetadgang. Installér først pakkerne med
`pip install -r requirements.txt`.

Disclaimer: This analysis is based on historical market data and statistical estimates. It is for informational purposes only and should not be considered financial advice or a guarantee of future returns. Actual performance may differ significantly.

Jeg har valgt at benytte følgende værider for risiko og afkast vurdering.

Expectet return
<0% - Extremly low
0–3% - Very low
3–6% - Low
6–10% - Moderate
10–15% - High
15–25% - Very high
>25% - Extremely high

Risk
0–5% - Very low
5–10% - Low
10–20% - Moderate
20–35% - High
35–60% - Very high
60–100% - Extremely high
