from functions import get_ticker, get_period, get_data, clean_data

ticker = get_ticker()
period = get_period(ticker)
data = get_data(ticker, period)

if data is not None:
    cleaned = clean_data(data)
    print("Original Rows: ", len(data))
    print("Cleaned Rows: ", len(cleaned))
    print("Removed Rows: ", len(data) - len(cleaned))
    print(cleaned.head())
    print(cleaned.isna().sum())

