import requests
from flask import Flask,render_template,request
from model import Coin

app=Flask(__name__)

@app.route("/",methods=["POST","GET"])
def index():
    if request.method=="POST": 
        coin=request.form["coin"].lower()
        try:
            search=requests.get(f"https://api.coingecko.com/api/v3/search?query={coin}").json()
            coin_id=search["coins"][0]["id"]

            price=requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies=usd").json()
            usd_price=price[coin_id]["usd"]

            
         
           
           
            return render_template("index.html",price=usd_price,coin=coin_id)
        
        
        except ValueError:
            erorr="coin not found"
            return render_template("index.html",erorr=erorr)
    return render_template("index.html")


if __name__=="__main__":
    app.run(debug=True)

    



