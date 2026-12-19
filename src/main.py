from functions import get_ticker, get_period, get_data

ticker = get_ticker()
period = get_period(ticker)
data = get_data(ticker, period)

if data is not None:
    print(data.head())
    print(data.info())
    print(data.isna().sum())
    print(data.index.duplicated().sum())
    print(data.columns)
    print(data.shape)

