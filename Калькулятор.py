import time
import pyautogui as pg

pg.hotkey("win", "r")
time.sleep(3)
pg.write("calc",interval=0.2)

pg.press("enter")
time.sleep(3)
pg.press("5")
pg.press("+")
pg.press("enter")
