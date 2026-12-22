# Potfolio-analyser
Portfolio analysis and Markowitz optimization in Python

Disclaimer: This analysis is based on historical market data and statistical estimates. It is for informational purposes only and should not be considered financial advice or a guarantee of future returns. Actual performance may differ significantly.

## Kør programmet

Kør fra projektets rodmappe (ikke fra `src`):

```bash
python3 -m src.analysis
```

Kræver Python 3.10+ og internetadgang. Installér først pakkerne med
`pip install -r requirements.txt`.

## Risiko- og afkastvurdering
Jeg har valgt at benytte følgende værider for risiko- og afkastvurdering.

### Expectet return
<0% - Extremly low
0–3% - Very low
3–6% - Low
6–10% - Moderate
10–15% - High
15–25% - Very high
\>25% - Extremely high

### Risk
0–5% - Very low
5–10% - Low
10–20% - Moderate
20–35% - High
35–60% - Very high
60–100% - Extremely high


## Output
Output for print(portfolio_analysis(portfolio_0)) i terminalen:

```bash
Disclaimer: This analysis is based on historical market data and statistical estimates. It is for informational purposes only and should not be considered financial advice or a guarantee of future returns. Actual performance may differ significantly.

Your portfolio's consisting of Microsoft Corporation, Amazon.com, Inc., Apple Inc., JPMorgan Chase & Co., Meta Platforms, Inc., BYD Company Limited, Novo Nordisk A/S, Moderna, Inc. with total value: 111000 DKK has been risk analized.

Your portfolio's expected annual return is 22.08%, which is classified as very high 
Your annual volatility is 25.51%, and your portfolio risk is high.

The current weight of assets in your portfolio is 
MSFT: 13.51%, AMZN: 18.02%, AAPL: 9.01%, JPM: 4.50%, META: 16.22%, 1211.HK: 13.51%, NOVO-B.CO: 18.02%, MRNA: 7.21% 

The optimal weight of assets for minimizing risk in your current portfolio is 
MSFT: 13.99%, AMZN: 13.86%, AAPL: 14.61%, JPM: 14.72%, META: 13.77%, 1211.HK: 14.98%, NOVO-B.CO: 14.07%, MRNA: 0.00% 

Which in DKK would be 
MSFT: 15531.74, AMZN: 15381.70, AAPL: 16212.34, JPM: 16342.25, META: 15286.29, 1211.HK: 16622.96, NOVO-B.CO: 15622.73, MRNA: 0.00
```