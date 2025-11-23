import tkinter as tk
from tkinter.colorchooser import askcolor

Okno = tk.Tk()
Okno.geometry("850x650")
Okno["bg"] = "grey"
Okno.title("Рисовашка)))")

kanva = tk.Canvas(Okno,width=780,height=650,bg="white")
kanva.grid(row=0,column=0,rowspan=9)

formu = "circle"
razmer = 15
color = "black"
def paint(event):
    if event.widget.__class__ is not tk.Canvas:
        return
    #print(event)
    if formu == "circle":
        kanva.create_oval(event.porodname - razmer, event.xarakname - razmer, event.porodname + razmer, event.xarakname + razmer,
                          fill=color, outline=color
                          )
    elif formu == "kvadrat":
        kanva.create_rectangle(event.porodname - razmer, event.xarakname - razmer, event.porodname + razmer, event.xarakname + razmer,
                               fill=color, outline=color)

    elif formu == "palochki1":
        kanva.create_line(event.porodname + razmer, event.xarakname - razmer, event.porodname - razmer, event.xarakname + razmer,
                          fill=color)

    elif formu == "palochki2":
        kanva.create_line(event.porodname - razmer, event.xarakname - razmer, event.porodname + razmer, event.xarakname + razmer,
                          fill=color)
    elif formu == "stirka":
        kanva.create_oval(event.porodname - razmer, event.xarakname - razmer, event.porodname + razmer, event.xarakname + razmer,
                          fill="white", outline="white")
def kist(newformu):
    global formu
    formu = newformu

def smenacolor():
    newcolor = askcolor(title="Выберите цвет")[1]
    print(newcolor)
    global color
    color = newcolor
    Raskraska.configure(bg=color)

def big1():
    global razmer
    if razmer < 150:
       razmer += 5
       Raskraska.configure(text=razmer)

def smull1():
    global razmer
    if razmer > 0:
        razmer -= 5
        Raskraska.configure(text=razmer)

image=tk.PhotoImage(file="./palitra3.png")
image=image.subsample(5)

kryg = tk.Button(Okno,text="🔴",font=("Arial",25),fg="white",bg="red", command=lambda:kist("circle"),width=3)
kryg.grid(row=0,column=1)

kvadrat = tk.Button(Okno,text="🟦",font=("Arial",25),fg="white",bg="cyan", command=lambda:kist("kvadrat"),width=3)
kvadrat.grid(row=1,column=1)

PulachkiRIGHT = tk.Button(Okno,text="//",font=("Arial",25),fg="white",bg="black", command=lambda:kist("palochki1"),width=3)
PulachkiRIGHT.grid(row=2,column=1)

PulachkiLEFT = tk.Button(Okno,text="\\\\",font=("Arial",25),fg="black",bg="white", command=lambda:kist("palochki2"),width=3)
PulachkiLEFT.grid(row=3,column=1)

Big = tk.Button(Okno,text="➕",font=("Arial",25),fg="white",bg="orange", command=big1,width=3)
Big.grid(row=4,column=1)

Smull = tk.Button(Okno,text="➖",font=("Arial",25),fg="white",bg="blue", command=smull1,width=3)
Smull.grid(row=5,column=1)

lastik = tk.Button(Okno,text="🧽",font=("Arial",25),fg="chocolate",bg="yellow", command=lambda:kist("stirka"),width=3)
lastik.grid(row=6,column=1)

ockustka = tk.Button(Okno,text="🧼",font=("Arial",25),fg="white",bg="purple",command=lambda:kanva.delete("all"),width=3)
ockustka.grid(row=7,column=1)

Raskraska = tk.Button(Okno,text=razmer,image=image,command=smenacolor,width=63,height=63)
Raskraska.grid(row=8,column=1)

#ockustka = tk.Button(Okno,image=image,command=lambda:kanva.delete("all"),width=70,height=70)
#ockustka.grid(row=7,column=1)







#image:
kanva.bind_all("<1>",paint)
kanva.bind_all("<B1-Motion>",paint)






























tk.mainloop()