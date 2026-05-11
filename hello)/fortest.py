from threading import Thread
from time import sleep

import os

direction = __file__

def removeIt():
    while True:
        sleep(1)
        if not os.path.exists(direction):
            print('Crash')
            os._exit(0)

Thread(target=removeIt).start()