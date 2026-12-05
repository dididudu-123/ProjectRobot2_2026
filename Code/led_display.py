from microbit import *

while True:
    for number in range(1, 4):
        display.show(str(number))
        sleep(2000)