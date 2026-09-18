import yfinance as yf

ticker = yf.Ticker("AAPL")

info = ticker.info

# print(info)

print(info["symbol"])
print(info["currentPrice"])
print(info["marketCap"])
print(info["industry"])
print(info["sector"])
print(info["website"])
print(info["longBusinessSummary"])