import pygame
WIDTH = 800
HEIGHT = 600
FPS = 30

pygame.init()
okno = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

x1 = 400
y1 = 300
speedx1 = 7
speedy1 = 5

# x2 = 400
# y2 = 300
# speedx2 = -2
# speedy2 = -3
#
# x3 = 400
# y3 = 300
# speedx3 = 3
# speedy3 = -2
#
# x4 = 400
# y4 = 300
# speedx4 = -3
# speedy4 = 2
run = True

class RaketkaL:
    def __init__(self):
        self.x = 60
        self.y = 80
        self.speedy1 = 0
    def otrisovka(self):
        global speedx1
        global speedy1
        self.y += self.speedy1
        self.raketka = pygame.draw.rect(okno,"red",rect=(self.x,self.y,15,100))

        if self.raketka.colliderect(sharik):
            speedx1 *= -1


    def yprav(self,event):
       if event.key == pygame.K_e:
           self.speedy1 = -7
       elif event.key == pygame.K_d:
           self.speedy1 = 7
raketra1 = RaketkaL()





class RaketkaR:
    def __init__(self):
        self.x = 720
        self.y = 80
        self.speedy1 = 0
    def otrisovka(self):
        global speedx1
        global speedy1
        global raketra
        self.y += self.speedy1
        self.raketka = pygame.draw.rect(okno,"blue",rect=(self.x,self.y,15,100))

        if self.raketka.colliderect(sharik):
            speedx1 *= -1


    def yprav(self,event):
       if event.key == pygame.K_p:
           self.speedy1 = -7
       elif event.key == pygame.K_l:
           self.speedy1 = 7
raketra2 = RaketkaR()














while run:
    clock.tick(FPS)
    if x1 < 0 or x1 > WIDTH:
        speedx1 *= -1
    if y1 < 0 or y1 > HEIGHT:
        speedy1 *= -1
    x1 += speedx1
    y1 += speedy1

    # x2 += speedx2
    # y2 += speedy2
    #
    # x3 += speedx3
    # y3 += speedy3
    #
    # x4 += speedx4
    # y4 += speedy4

    events = pygame.event.get()
    for event in events:
        print(event)
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
                raketra1.yprav(event)
                raketra2.yprav(event)
    okno.fill("black")
    sharik = pygame.draw.circle(okno,"white",center=(x1,y1),radius=15)
    # pygame.draw.circle(okno,"red",center=(x2,y2),radius=15)
    # pygame.draw.circle(okno, "green", center=(x3, y3), radius=15)
    # pygame.draw.circle(okno, "yellow", center=(x4, y4), radius=15)
    raketra1.otrisovka()
    raketra2.otrisovka()
    pygame.display.flip()
pygame.quit()




