import yfinance as yf
import matplotlib.pyplot as plt

def check_ticker(ticker):
    ticker = ticker.strip().upper()
    if not ticker:
        return False, "\n Ticker Cannot Be Empty.\n", None
    try:
        data = yf.download(ticker, period='1mo')
        if data.empty:
            return False, "\n No Market Data Found!\n", None
        return True, ticker, yf.Ticker(ticker).info['longName']
    except Exception:
        return False, "\n Market Data Couldn't Be Found,\n Please Try Again!\n", None

def get_ticker():
    ticker = input(" Enter a Valid Ticker Symbol : ")
    signal, ticker, name = check_ticker(ticker)
    if signal:
        print(f"{ticker} is a valid ticker for {name}\n")
    else: print(ticker)
