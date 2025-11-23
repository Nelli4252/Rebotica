
import time
import pyautogui as pg

time.sleep(10)
pozik = pg.position()
print(pozik)

pg.dragRel(0,120,duration=2)
pg.dragRel(120,0,duration=2)
pg.dragRel(0,-120,duration=2)
pg.dragRel(-120,0,duration=2)
pg.dragRel(60,-30,duration=2)
pg.dragRel(0,120,duration=2)
pg.dragRel(120,0,duration=2)
pg.dragRel(0,-120,duration=2)
pg.dragRel(-120,0,duration=2)
pg.dragRel(120,0,duration=2)
pg.dragRel(-60,30,duration=2)
pg.dragRel(0,120,duration=2)
pg.dragRel(60,-30,duration=2)
pg.dragRel(-60,30,duration=2)
pg.dragRel(-120,0,duration=2)
pg.dragRel(60,-30,duration=2)