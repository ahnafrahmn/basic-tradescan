import yfinance as yf
import matplotlib.pyplot as plt

def check_ticker(ticker):
    ticker = ticker.strip().upper()
    if not ticker:
        return False, "\n Ticker Cannot Be Empty.\n", None
    try:
        data = yf.download(ticker, period='1d')
        if data.empty:
            return False, "\n No Market Data Found!\n", None
        return True, ticker, yf.Ticker(ticker).info['displayName'] or yf.Ticker(ticker).info['longName'] or yf.Ticker(ticker).info['shortName'] or ticker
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
    if ticker is False: return False
    isValid, ticker, name = check_ticker(ticker)

    period_list = ['1d', '5d', '1mo', '3mo', '6mo', '1y', '2y', '5y', '10y', 'ytd', 'max']
    print(name)
    while isValid:
        try:
            period = int(input(" Please Select Timeframe From Following Options? \n (1) 1-Day,\t\t (2) 5-Days,\t\t (3) 1-Month,\n (4) 3-Months,\t\t (5) 6-Months,\t\t (6) 1-Year,\n (7) 2-Years,\t\t (8) 5-Years,\t\t (9) 10-Years,\n (10) Year-To-Date,\t (11) Maximum\n\n "))
            if period<1 or period>11: raise ValueError  
            else: print(f"{period} is a valid input")
            break
        except Exception:
            print("Invalid Input! A Valid Input Must Be A Number Between 1 to 11\n")
    data = yf.download(ticker, period=period_list[period-1])
    data['Close'].plot(figsize=(20, 12), xlabel='Date', ylabel='Price in USD', legend=name, title=name, grid=True)
    plt.show()

   
get_period(get_ticker())
