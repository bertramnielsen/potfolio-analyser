import pandas as pd
import yfinance as yf
import numpy as np
from numpy.typing import ArrayLike

type aktie = list[float]

def hent_afkast(tickers: list[str], period: str) -> list[list[float]]:
    """Returnerer en liste af aktier, hvor hver aktie er en liste af daglige afkast."""
    priser = yf.download(tickers, period=period, auto_adjust=True)["Close"]
    afkast = priser.pct_change().dropna()
    if afkast.empty:
        raise ValueError(f"Ingen data fundet for {tickers}. Tjek tickersymbolerne.")
    return [afkast[t].tolist() for t in tickers]

def daily_return_1y(potfolio : list[str]): 
    return hent_afkast(potfolio, period="1y")

def ticker_to_name(ticker: str) -> str:
    stock = yf.Ticker(ticker)
    return stock.info.get("longName", ticker)
