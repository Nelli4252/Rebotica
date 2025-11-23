import time

import random
import tkinter as tk


Okno = tk.Tk()
Okno.geometry("800x600")
Okno["bg"] = "Grey"
Okno.title("Мини-пиццерия")
Okno.iconbitmap("Pizza.ico")

kanva = tk.Canvas(Okno,width=800,height=450,bg="saddlebrown")
kanva.grid(row=0,column=0,columnspan=6)
text = kanva.create_text(400,25,font=("Arial",20),anchor="center",fill="white")
class Pizza:
    def __init__(self):
        razmer = [("маленькая",90),("средняя",120),("большая",145)]
        nameruzmerm,self.rudiys = random.choice(razmer)
        print(self.rudiys)

        self.pizza = [kanva.create_oval(400-self.rudiys,300-self.rudiys,400+self.rudiys,300+self.rudiys,fill="wheat")]

        prodykt = ["пепперони","курица","сыр","грибы","колбаски"]
        self.zakaz = ["Cоус"]+[random.choice(prodykt) for x in range(random.randint(1,6))]
        print(self.zakaz)
        kanva.itemconfig(text,text=self.zakaz)

        self.speed = 0

    def move(self):
        for x in self.pizza:
            kanva.move(x,self.speed,0)
        xtesta = kanva.coords(self.pizza[0])[0]
        if xtesta > 800:
            for x in self.pizza:
                kanva.delete(x)
            self.__init__()

pizza = Pizza()

def Soyssis():
    if pizza.speed == 0:
        rudiys = pizza.rudiys * 0.9
        pizza.pizza.append(kanva.create_oval(400-rudiys, 300-rudiys, 400+rudiys, 300+rudiys, fill="maroon"))
        global pechka
        pechka = tk.Button(Okno, text="В печь!", font=("Arial", 30), fg="grey", bg="LightGrey", command=Pechkas)
        pechka.place(x=623, y=50)

def Pepperonis():
    if pizza.speed == 0:
        for pep in range(9):
            radiys = int(pizza.rudiys * 0.7)
            x = random.randint(400 - radiys, 400 + radiys)
            y = random.randint(300 - radiys, 300 + radiys)
            pizza.pizza.append(kanva.create_oval(x - 10, y - 10, x + 10, y + 10, fill="Crimson"))

def Cheeses():
    if pizza.speed == 0:
        for pep in range(100):
            radiys = int(pizza.rudiys * 0.7)
            x = random.randint(400 - radiys, 400 + radiys)
            y = random.randint(300 - radiys, 300 + radiys)
            pizza.pizza.append(kanva.create_rectangle(x - 7, y - 7, x + 7, y + 7, fill="yellow",outline="yellow"))

def Chickensi():
    if pizza.speed == 0:
        for pep in range(20):
            radiys = int(pizza.rudiys * 0.7)
            x = random.randint(400 - radiys, 400 + radiys)
            y = random.randint(300 - radiys, 300 + radiys)
            pizza.pizza.append(kanva.create_rectangle(x - 7, y - 11, x + 7, y + 11, fill="pink"))

def Gribochki():
    if pizza.speed == 0:
        for pep in range(5):
            radiys = int(pizza.rudiys * 0.7)
            x = random.randint(400 - radiys, 400 + radiys)
            y = random.randint(300 - radiys, 300 + radiys)
            pizza.pizza.append(kanva.create_oval(x - 15, y - 15, x + 15, y + 15, fill="Tan"))

def Kolbaski():
    if pizza.speed == 0:
        for pep in range(7):
            radiys = int(pizza.rudiys * 0.7)
            x = random.randint(400 - radiys, 400 + radiys)
            y = random.randint(300 - radiys, 300 + radiys)
            pizza.pizza.append(kanva.create_oval(x - 10, y - 13, x + 10, y + 13, fill="HotPink"))

def Pechkas():
    pizza.speed = 15
    pechka.destroy()

soyss = tk.Button(Okno,text="🥫",font=("Arial",44),fg="red",bg="maroon",command=Soyssis)
soyss.grid(row=2,column=0)

chicken = tk.Button(Okno,text="🍗",font=("Arial",44),fg="PaleVioletRed",bg="pink", command=Chickensi)
chicken.grid(row=2,column=1)

pepperony = tk.Button(Okno,text="🍪",font=("Arial",44),fg="LightCoral",bg="Crimson", command=Pepperonis)
pepperony.grid(row=2,column=2)

gribochki = tk.Button(Okno,text="🍄",font=("Arial",44),fg="Cornsilk",bg="Tan", command=Gribochki)
gribochki.grid(row=2,column=3)

cheese = tk.Button(Okno,text="🧀",font=("Arial",44),fg="orange",bg="yellow", command=Cheeses)
cheese.grid(row=2,column=4)

kolbaski = tk.Button(Okno,text="🥖",font=("Arial",44),fg="DeepPink",bg="HotPink", command=Kolbaski)
kolbaski.grid(row=2,column=5)

pechka = tk.Button(Okno,text="В печь!",font=("Arial",30),fg="grey",bg="LightGrey", command=Pechkas)

while True:
    Okno.update()
    Okno.update_idletasks()
    time.sleep(1/70)
    pizza.move()