import requests, time, os
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
TARGET = 3790

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot Bedul Jalan!"

def run_web():
    app.run(host='0.0.0.0', port=10000)

def kirim(pesan):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": pesan})

def jalanin_bot():
    kirim("Bot Bedul udah ON! Lagi jagain XAUUSD target 3790, lu bisa tidur!")
    while True:
        try:
            r = requests.get("https://data-asg.goldprice.org/dbXRates/USD").json()
            harga = r['items'][0]['curr']
            print(f"Harga: {harga}", flush=True)
            if harga >= TARGET:
                kirim(f"Bos! XAUUSD udah {harga:.2f}! Target {TARGET} kena!")
                break
        except Exception as e:
            print(f"Error: {e}", flush=True)
        time.sleep(60)

Thread(target=run_web).start()
jalanin_bot()
