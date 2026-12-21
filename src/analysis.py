import pandas as pd
import yfinance as yf
import numpy as np
from numpy.typing import ArrayLike
from scipy.optimize import minimize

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

def even_weight(aktier : list[aktie]) -> np.ndarray:
    n = len(aktier)
    if n == 0:
        raise ValueError ("Portefølgen skal indeholde mindst en aktie")
    return np.full(n, 1/n)

def normalize_weights(x : list[float]) -> np.ndarray:
    """Gør en liste vilkårlige positive tal (beløber investeret i hver aktie) om til vægte, der summerer til 1."""
    x = np.asarray(x, dtype=float)
    if x.sum() == 0:
        raise ValueError("Summen må ikke være 0")
    return x / x.sum()


def weights_from_free(fri) -> np.ndarray:
    """Vægtene skal summere til 1, så du kan kun vælge frit for alle aktier undtagen den sidste. 
    Den sidste vægt er bestemt af de andre: den får det, der er tilbage."""
    fri = np.asarray(fri, dtype=float)
    return np.append(fri, 1 - fri.sum())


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