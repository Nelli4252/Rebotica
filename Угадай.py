import tkinter as tk

Okno = tk.Tk()
Okno.geometry("600x800")
Okno["bg"] = "green"

def Knopa():
    tekst.configure(text="Кто такая - Pyla?")
    knopockka.destroy()
tekst = tk.Label(Okno,text="Кто такая - Pyla?",font=("Arial",50),fg="yellow",bg="white")
tekst.pack()

def Knopka():
    tekst.configure(text="НЕверно;(")

knopockka = tk.Button(Okno,text="Название функции",font=("Arial",25),fg="yellow",bg="white",command=Knopka)
knopockka.pack()

def Knopka():
    tekst.configure(text="НЕверно;(")

knopockka = tk.Button(Okno,text="Квадрат",font=("Arial",25),fg="yellow",bg="white", command=Knopka)
knopockka.pack()

def Knopka():
    tekst.configure(text="Верно!;)")

knopockka = tk.Button(Okno,text="Черепашка",font=("Arial",25),fg="yellow",bg="white", command=Knopka)
knopockka.pack()

def Knopka():
    tekst.configure(text="НЕверно;(")

knopockka = tk.Button(Okno,text="Круг",font=("Arial",25),fg="yellow",bg="white",command=Knopka)
knopockka.pack()

tk.mainloop()







