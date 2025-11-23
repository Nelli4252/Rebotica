import random
import time


golyb = ["Перцы","Фарш","Рис"]
for x in range(3):
    slyq_prodykt = random.choice(golyb)
    print(slyq_prodykt)


vrema = 10
for x in range(vrema):
    time.sleep(1)
    print(vrema-x)

vrema = 11
for x in range(vrema):
    time.sleep(1)
    print(x)