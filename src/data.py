import pandas as pd
import yfinance as yf
import numpy as np
from numpy.typing import ArrayLike


def get_prices(tickers: list[str], start: str) -> pd.DataFrame:
    """Hent justerede lukkekurser for en liste af tickers."""
    data = yf.download(tickers, start=start, auto_adjust=True)["Close"]
    return data.dropna(how="all")


if __name__ == "__main__":
    prices = get_prices(["AAPL", "MSFT", "NOVO-B.CO"], start="2020-01-01")
    print(prices.tail())


type aktie = list[float]

a_eks = [11.2, 11.9, 12.8, 15.8, 16.2, 14.3, 13.2, 15.4]
b_eks = [55.4, 67.8, 52.8, 43.9, 39.3, 44.2, 47.8, 55.6]

