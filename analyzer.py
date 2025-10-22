import pandas as pd
import time
import logging

logging.basicConfig(level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

def analyze():
    path="data/stock_stream.csv"
    logging.info("start analysis loop")
    while True:
        try:
            df=pd.read_csv(path)
            mean=df['price'].tail(5).mean()
            last=df['price'].iloc[-1]
            logging.info(f"last={last} mean(5)={round(mean,2)}")
            time.sleep(3)
        except KeyboardInterrupt:
            logging.info("stopped")
            break
        except Exception as e:
            logging.error(e)
            time.sleep(2)
