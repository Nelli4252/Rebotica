import time
import pyautogui as pg


def skrin():
    time.sleep(5)
    pozik1 = pg.position()
    print(pozik1)
    time.sleep(5)
    pozik2 = pg.position()
    print(pozik2)
    width = pozik2.x - pozik1.x
    height = pozik2.y - pozik1.y
    pg.screenshot("skrin.png",region=(pozik1.x,pozik1.y,width,height))

skrin()

def nuiti_knopky():
       knopka = pg.locateOnScreen("skrin.png")
       print(knopka)
       x,y = pg.center(knopka)
       pg.click(x,y,300,interval=0.1)






nuiti_knopky()