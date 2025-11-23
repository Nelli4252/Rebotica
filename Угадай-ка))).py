import tkinter as tk

Okno = tk.Tk()
Okno.geometry("600x800")
Okno["bg"] = "green"

def Knopa():
    tekst.configure(text="Кто такая - Pyla?")
tekst = tk.Label(Okno,text="Кто такая - Pyla?",font=("Arial",50),fg="yellow",bg="white")
tekst.pack()

def NEknopka():
    tekst.configure(text="НЕверно;(")
    knopockka3.configure(command=NEknopka)
    knopockka1.destroy()
    knopockka2.destroy()
    knopockka4.destroy()
def Knopka():
    tekst.configure(text="Верно!;)")
knopockka1 = tk.Button(Okno,text="Название функции",font=("Arial",25),fg="yellow",bg="white",command=NEknopka)
knopockka1.pack()

knopockka2 = tk.Button(Okno,text="Квадрат",font=("Arial",25),fg="yellow",bg="white", command=NEknopka)
knopockka2.pack()

knopockka3 = tk.Button(Okno,text="Черепашка",font=("Arial",25),fg="yellow",bg="white", command=Knopka)
knopockka3.pack()

knopockka4 = tk.Button(Okno,text="Круг",font=("Arial",25),fg="yellow",bg="white",command=NEknopka)
knopockka4.pack()

tk.mainloop()






