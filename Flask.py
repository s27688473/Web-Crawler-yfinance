from flask import Flask
from flask import request  #獲取用戶登入訊息
from flask import render_template  #樣板引擎
from flask import session  #使用者狀態管理
import os
import yfinance as yf
import pandas as pd
import mplfinance as mpf
import matplotlib
matplotlib.use('Agg')



app=Flask(
    __name__,  #建立Application物件
    static_folder="static",  #靜態檔案的資料夾名稱
    static_url_path="/"  #靜態檔案對應的網址路徑:http://127.0.0.1:3000/檔案名稱
)

# 設置 secret_key，用於加密會話
app.secret_key = "123"  # 用一個隨機生成的長字符串來替換這個密鑰

#建立網站首頁的回應方式
@app.route("/")
def templates():
    return render_template("input.html")  #在資料夾templates中讀取templates.html

@app.route("/input", methods=["GET","POST"])
def users_input():
    user_input=request.args.get("user_input")
    if len(user_input)<1:
        return render_template("error.html")
    session["user_input"]=user_input
    ticker=yf.Ticker(user_input)
    stock_info = ticker.info
    if "symbol" in stock_info:
        company_name = stock_info["longName"]
        time=["5d","1mo","6mo","1y","5y","max"]
        for i in time:
                data=ticker.history(i)
                pd_data=pd.DataFrame(data)
                mmc=mpf.make_marketcolors(up="red",down="green",volume="inherit")
                mavColors=(["#F2F000","#0048FF","#FF00E1"])
                newStyle=mpf.make_mpf_style(marketcolors=mmc,mavcolors=mavColors)
                static=(f"{user_input}_{i}.png")
                img_path=os.path.join("static",static)
                mpf.plot(pd_data,type="candle",volume=True,style=newStyle,savefig=img_path)
        ten_data=pd_data.tail(10)
        print(ten_data)
        return render_template("stock.html",user_input=user_input,img=static,company_name=company_name,ten_data=ten_data)
    else:
        return render_template("error.html")

@app.route("/pddata", methods=["GET","POST"])
def pddata():
    user_input=session.get("user_input")
    mySymbol=user_input
    ticker=yf.Ticker(mySymbol)
    data=ticker.history("1mo")
    pd_data=pd.DataFrame(data)
    return render_template("pddata.html",pd_data=pd_data,user_input=user_input)

@app.route("/data", methods=["GET","POST"])
def data():
    user_input=session.get("user_input")
    mySymbol=user_input
    ticker=yf.Ticker(mySymbol)
    info = ticker.info
    return render_template("data.html",user_input=user_input,info=info)


@app.route("/kline", methods=["GET","POST"])
def kline():
    message = ""
    img = "home.jpg"  # 預設圖片文件名
    user_input=session.get("user_input")
    if request.method == "POST":
        button_value = request.form.get("button")
        img = f"{user_input}{button_value}.png"
        print(img)
        message = f"{user_input}"
    return render_template("click.html", message=message, img=img)

#啟動網站伺服器
app.run(host="0.0.0.0",port=5000) #()內可以設定埠號
