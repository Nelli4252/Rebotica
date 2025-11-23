import time
import pyautogui as pg

time.sleep(15)
pozik = pg.position()
print(pozik)

# pg.moveTo(porodname=700,xarakname=14,duration=3)
# pg.moveRel(100,400,duration=3)
# pg.moveTo(porodname=963,xarakname=14,duration=3)
# pg.click()



pg.dragRel(0,120,duration=3)
pg.dragRel(120,0,duration=3)
pg.dragRel(0,-120,duration=3)
pg.dragRel(-120,0,duration=3)








