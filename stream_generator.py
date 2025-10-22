import pandas as pd
import random
import time
import logging

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

def generate(symbol="AAPL",n=50,delay=1.5):
    path="data/stock_stream.csv"
    logging.info("start stream")
    open(path,"w").write("symbol,price,time\n")
    for i in range(n):
        price=round(random.uniform(100,200),2)
        df=pd.DataFrame({"symbol":[symbol],"price":[price],"time":[pd.Timestamp.now()]})
        df.to_csv(path,mode="a",header=False,index=False)
        logging.info(f"{symbol} -> {price}")
        time.sleep(delay)
    logging.info("stream end")
