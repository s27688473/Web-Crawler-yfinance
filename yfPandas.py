import yfinance as yf
import pandas as pd
import mplfinance as mpf
mySymbol="2330.TW"
ticker=yf.Ticker(mySymbol)
data=ticker.history("1y")
pd_data=pd.DataFrame(data)
#取前5筆資料
print(pd_data.head(5))
#取後5筆資料
print(pd_data.tail(5))
#取欄位名稱
print(pd_data.columns)
#取欄位資料
print(pd_data["Close"])
#取index(索引列)
print(pd_data.index)
#pd_data.to_csv("test.csv")
financeData=ticker.financials
fin_data=pd.DataFrame(financeData)
#fin_data.to_csv("fin.csv")
print(pd_data.loc["2024-07-17"])
print(pd_data.sort_index(ascending=False).sort_values("High",ascending=False).head(20))
# pd_data["Close"].tail(20).plot()
# pd_data["High"].tail(20).plot()
# plt.show()

taiwan_2330 = yf.Ticker("2330.TW")
df = taiwan_2330.history(period="1mo")

# 檢查數據是否成功下載
# if df.empty:
#     print("股票數據下載失敗或沒有數據。")
# else:
#     # 繪製 K 線圖
#     mpf.plot(df, type='candle', style='charles', title='2330', volume=True)