import threading
from stream_generator import generate
from analyzer import analyze

if __name__=="__main__":
    t1=threading.Thread(target=generate)
    t2=threading.Thread(target=analyze)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
