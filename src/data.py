import pandas as pd
import yfinance as yf
import numpy as np


"""def get_prices(tickers: list[str], start: str) -> pd.DataFrame:
    """"""Hent justerede lukkekurser for en liste af tickers.""""""
    data = yf.download(tickers, start=start, auto_adjust=True)["Close"]
    return data.dropna(how="all")


if __name__ == "__main__":
    prices = get_prices(["AAPL", "MSFT", "NOVO-B.CO"], start="2020-01-01")
    print(prices.tail())"""


type aktie = list[float]

a_eks = [11.2, 11.9, 12.8, 15.8, 16.2, 14.3, 13.2, 15.4]
b_eks = [55.4, 67.8, 52.8, 43.9, 39.3, 44.2, 47.8, 55.6]

def mean_return(a : aktie): 
    return sum(a) / len(a)  

def mr_matrix(aktier: list[aktie]) -> list[float]:
    return list(map(mean_return, aktier))

def dev(a : aktie):
    dev_lst = []
    for t in a:
        dev_lst.append(t - mean_return(a))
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
    return sigma_lst

