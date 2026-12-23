import pandas as pd
import yfinance as yf
import numpy as np
from numpy.typing import ArrayLike
from scipy.optimize import minimize
from data import daily_return_1y, ticker_to_name


# For at lave analysen men den nuværende portefølje "portfolio_0" indsættes følgende i terminalen:
# python3 analysis.py


type aktie = list[float]

def mean_return(aktie : aktie): 
    return sum(aktie) / len(aktie)  

def mr_matrix(aktier: list[aktie]) -> list[float]:
    return np.array(list(map(mean_return, aktier)))

def dev(aktier : aktie):
    dev_lst = []
    m = mean_return(aktier)
    for t in aktier:
        dev_lst.append(t - m)
    return dev_lst

def cov(a_0 : aktie, a_1 : aktie) -> float:
    if len(a_0) != len(a_1):
        raise ValueError("Aktierne skal have lige mange observationer")
    return (1/(len(a_0) - 1)) * sum([x * y for x, y in zip(dev(a_0), dev(a_1))])

def cov_matrix(aktier: list[aktie]) -> list[list[float]]:
    sigma_lst = []
    for a in aktier:
        raekke = []
        for b in aktier:
            raekke.append(cov(a, b))
        sigma_lst.append(raekke)
    return np.array(sigma_lst)

# Følgende funktioner er "vægt" funktioner
# Denne kode tillader ikke negative vægte / short-selling

def check_weights(w, aktier) -> np.ndarray:
    """Checker at vægterne er gyldige"""
    w = np.asarray(w, dtype=float)
    if w.ndim != 1 or len(w) != len(aktier):
        raise ValueError(f"Der skal være én vægt pr. aktie: {len(aktier)} aktier, men {len(w)} vægte")
    if not np.isclose(w.sum(), 1.0):
        raise ValueError(f"Vægtene skal summere til 1, men summerer til {w.sum():.4f}")
    if np.any(w < 0):
        raise ValueError("Negative vægte er ikke tilladt")
    return w

def even_weight(n : int) -> np.ndarray:
    if n == 0: # n er antallet af aktier i porteføljen
        raise ValueError ("Porteføljen skal indeholde mindst en aktie")
    return np.full(n, 1/n)

def normalize_weights(x : list[float]) -> np.ndarray:
    """Laver en liste af vilkårlige positive tal (beløb investeret i hver aktie) om til vægte, der summerer til 1."""
    x = np.asarray(x, dtype=float)
    if x.sum() == 0:
        raise ValueError("Summen må ikke være 0")
    return x / x.sum()

def varians_fra_cov_matrix(w: ArrayLike, sigma: np.ndarray) -> float:
    w = np.asarray(w, dtype=float)
    return float(w @ sigma @ w)

def expd_return_fra_mean_return(w: ArrayLike, my: np.ndarray) -> float:
    w = np.asarray(w, dtype=float)
    return float(my @ w)

def varians(aktier: list[aktie], w: ArrayLike) -> float:
    w = check_weights(w, aktier)
    return varians_fra_cov_matrix(w, cov_matrix(aktier))

def expd_return(aktier: list[aktie], w: ArrayLike) -> float:
    w = check_weights(w, aktier)
    return expd_return_fra_mean_return(w, mr_matrix(aktier))

# Nedenstående funktioner minimerer varians ved at ændre på vægten af aktierne

def min_var(sigma : np.ndarray) -> np.ndarray:
   n = len(sigma)
   start = even_weight(n)
   graenser = [(0, 1)]* n
   krav = [{"type": "eq", "fun": lambda w: np.sum(w) - 1}] # bibetingelsen sum af vægt = 1 <=> sum af vægt -1 = 0

   res = minimize(
        varians_fra_cov_matrix,
        start,
        args=(sigma,),
        method="SLSQP",
        bounds=graenser,
        constraints=krav,
    )
   if not res.success:
        raise RuntimeError(res.message)
   return res.x

def portfolio_min_var(aktier : list[aktie]) -> np.ndarray:
    sigma = cov_matrix(aktier)
    return min_var(sigma)


# Med nedenstående funktion udregnes risiko, forventet afkast, optimal samt nuværende aktievægt for en vilkårlig portefølje.
# Funktionen tager som input en liste af (string, float)tupler, hvor stringen er tickersymbolet for en vilkårlig aktie hentet fra Yahoo Finance 
# og floaten er investeret værdi i den dertilhørende aktie
# Derudover tager funktionen også en string som input som repræsenterer valutaen. Selve valutaen er som udgangspunkt sat til DKK, men kan ændres hvis det ønskes.
# Output er en lang string som en slags sammenhængende beskrivende tekst.

def portfolio_analysis(portfolio_zip: list[(str, float)], valuta : str = "DKK") -> str:
    aktie_ticker = []
    investment = []
    for tpl in portfolio_zip:
        aktie_ticker.append(tpl[0])
        investment.append(tpl[1])
    total_investment = sum(investment)
    total_investment_label = str(total_investment) + " " + valuta
    one_year_data = daily_return_1y(aktie_ticker) # daily_return_1y er en funktion fra data.py og giver som output en liste af floats, som repræsentere procentvis ændring i afkast pr. dag i et år fra dags dato.
    weight = normalize_weights(investment)
    weight_zip = ", ".join(
        f"{ticker}: {weight:.2%}"
        for ticker, weight in zip(aktie_ticker, weight)
    )
    optimal_weight = portfolio_min_var(one_year_data)
    optimal_weight_zip = ", ".join(
    f"{ticker}: {weight:.2%}"
    for ticker, weight in zip(aktie_ticker, optimal_weight)
    )
    optimal_investment = list(map(lambda x: x * total_investment, optimal_weight))
    optimal_investment_zip = ", ".join(
        f"{ticker}: {amount:.2f}"
        for ticker, amount in zip(aktie_ticker, optimal_investment)
    )
    e_return = (expd_return(one_year_data, weight) * 252)
    e_return_label = f"{(e_return):.2%}"
    return_label = ""
    if 0.00 < e_return < 0.03:
        return_label = "very low"
    elif 0.03 < e_return < 0.06:
        return_label = "low"
    elif 0.06 < e_return < 0.10:
        return_label = "moderate"
    elif 0.10 < e_return < 0.15:
        return_label = "high"
    elif 0.15 < e_return < 0.25:
        return_label = "very high"
    elif e_return > 0.25: 
        return_label = "extremely high"
    var_daily = varians(one_year_data, weight)
    vol_annually = (var_daily * 252) ** 0.5
    risk_label = ""
    if vol_annually < 0.00:
        risk_label = "extemly low"
    elif 0.00 < vol_annually < 0.05:
        risk_label = "very low"
    elif 0.05 < vol_annually < 0.10:
        risk_label = "low"
    elif 0.10 < vol_annually < 0.20:
        risk_label = "moderate"
    elif 0.20 < vol_annually < 0.35:
        risk_label = "high"
    elif 0.35 < vol_annually < 0.60:
        risk_label = "very high"
    elif 0.60 < vol_annually < 1.0:
        risk_label = "extremly high"
    return f"\nDisclaimer: This analysis is based on historical market data and statistical estimates. It is for informational purposes only and should not be considered financial advice or a guarantee of future returns. Actual performance may differ significantly.\n\nYour portfolio's consisting of {", ".join(str(ticker_to_name(item)) for item in aktie_ticker)} with total value: {total_investment_label} has been risk analized.\n\nYour portfolio's expected annual return is {e_return_label}, which is classified as {return_label} \nYour annual volatility is {vol_annually:.2%}, and your portfolio risk is {risk_label}.\n\nThe current weight of assets in your portfolio is \n{weight_zip} \n\nThe optimal weight of assets for minimizing risk in your current portfolio is \n{optimal_weight_zip} \n\nWhich in {valuta} would be \n{optimal_investment_zip}"


# Input til funktionen
portfolio_0 = [("MSFT", 15000), ("AMZN", 20000), ("AAPL", 10000), ("JPM", 5000), ("META", 18000), ("1211.HK", 15000), ("NOVO-B.CO", 20000), ("MRNA", 8000)]


print(portfolio_analysis(portfolio_0))