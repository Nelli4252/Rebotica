import tkinter as tk

Okno = tk.Tk()
Okno.geometry("600x600")
Okno["bg"] = "black"

def Knopka():
    #tekst.destroy()
     tekst.configure(text="Как дела?")
     knopockka.configure(text="Хорошо",command=Knopa)

def Knopa():
    tekst.configure(text="Я очень ра(д,да)")
    knopockka.destroy()
tekst = tk.Label(Okno,text="Привет мир!",font=("Arial",25),fg="green",bg="black")
tekst.pack()

knopockka = tk.Button(Okno,text="Привет!",font=("Arial",25),fg="green",bg="black",command=Knopka)
knopockka.pack()











tk.mainloop()