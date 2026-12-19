import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt



def check_ticker(ticker):
    ticker = ticker.strip().upper()
    if not ticker:
        return False, "\n Ticker Cannot Be Empty.\n", None
    try:
        data = yf.download(ticker, period='5d')
        if data.empty:
            return False, "\n No Market Data Found!\n", None
        info = yf.Ticker(ticker).info
        name = info.get('displayName') or info.get('longName') or info.get('shortName') or ticker
        return True, ticker, name
    except Exception:
        return False, "\n Market Data Couldn't Be Found,\n Please Try Again!\n", None


def get_ticker():
    ticker = input(" Enter a Valid Ticker Symbol : ")
    isValid, ticker, name = check_ticker(ticker)
    if isValid:
        print(f"{ticker} is a valid ticker for {name}\n")
        return ticker
    else: 
        print(ticker) # Message
        return False


def get_period(ticker):     # 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max
    if not ticker: return False
    isValid = True

    period_list = ['1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max']
    while isValid:
        try:
            period = int(input(" Please Select Timeframe From Following Options? \n (1) 1-Day,\t\t (2) 5-Days,\t\t (3) 1-Month,\n (4) 3-Months,\t\t (5) 6-Months,\t\t (6) 1-Year,\n (7) 2-Years,\t\t (8) 5-Years,\t\t (9) 10-Years,\n (10) Year-To-Date,\t (11) Maximum\n\n "))
            if period<1 or period>11: raise ValueError  
            else: print(f"{period} is a valid input")
            break
        except Exception:
            print("Invalid Input! A Valid Input Must Be A Number Between 1 to 11\n")
    return period_list[period-1]


def get_data(ticker, period):
    if not ticker or not period: return None
    data = yf.download(ticker, period=period)
    if data.empty: return None
    return data


def clean_data(data):
    data = data.copy()
    if isinstance(data.columns, pd.MultiIndex): data.columns = data.columns.get_level_values(0)
    data = data.sort_index()
    data = data[~data.index.duplicated(keep='last')]
    data = data.dropna(subset=['Open', 'High', 'Low', 'Close', 'Volume'])
    data = data[(data['Open'] > 0) & (data['Close'] > 0) & (data['High'] > 0) & (data['Low'] > 0) & (data['Volume'] >= 0) & (data['High'] >= data['Low']) & (data['High'] >= data['Open']) & (data['High'] >= data['Close']) & (data['Low'] <= data['Open']) & (data['Low'] <= data['Close'])]
    return data


