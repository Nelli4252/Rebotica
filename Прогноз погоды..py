import tkinter as tk

import requests
from bs4 import BeautifulSoup

okno = tk.Tk()
okno.geometry("900x500")
okno["bg"] = "LightSkyBlue"
okno.title("Прогноз")

label1 = tk.Label(okno, text="Название городов",font=("Monotype Corsiva",13),bg="LightSkyBlue",wraplength=890)
label1.pack()

text = tk.Entry(okno, width=60)
text.pack()

def Knopka():
    user_citi = text.get().lower()
    if user_citi in rezgetcities:
        link = rezgetcities[user_citi]
        exs = Pogoda(link)
        temperatyra = exs.poisk_pogoda()
        label2.configure(text=temperatyra,fg="black")
    else:
        label2.configure(text="Город не найден",fg="red")


knopka = tk.Button(okno,text="Поиск погоды",font=("Monotype Corsiva",15),fg="black",bg="white",command=Knopka)
knopka.pack()

label2 = tk.Label(okno, text="Введите название города:",font=("Monotype Corsiva",13),bg="LightSkyBlue",wraplength=890)
label2.pack()



class Pogoda:
    def __init__(self,href):
        self.href = href
        strani4ka = requests.get(href).text
        self.soup = BeautifulSoup(strani4ka,"html.parser")

    def poisk_pogoda(self):
        div = self.soup.find("div",{"id":"archiveString"})
        # print(div)
        if div is not None:
            temperatyra = div.find("span",{"class":"t_0"}).text
            print(temperatyra)
            if "-" in temperatyra:
                temperatyra+="❄"
            else:
                temperatyra+="☀"


            return temperatyra
        else:
            regioncities = self.GetCities()
            key = regioncities.keys()
            key = ", ".join(key)
            label1.configure(text=key)
            for citi in regioncities:
                rezgetcities[citi.lower()] = rezgetcities[citi]

    def GetCities(self):
        cities = self.soup.find_all("a")
        # print(cities)
        rezyltat = {}
        for citi in cities:
            # print(citi)
            name = citi.text


            if name not in ["Мобильная версия","Главная","О сайте","Частые вопросы (FAQ)","Контакты",
                            "Беларусь","Литва","Украина","Все страны","",">>>","См. на карте"]:
                # print(name)
                link = "https://rp5.ru"+citi["href"]
                # print(link)
                rezyltat[name] = link
        return rezyltat
                 




pogoda = Pogoda(href="https://rp5.ru/%D0%9F%D0%BE%D0%B3%D0%BE%D0%B4%D0%B0_%D0%B2_%D0%A0%D0%BE%D1%81%D1%81%D0%B8%D0%B8")
# pogoda.poisk_pogoda()
rezgetcities = pogoda.GetCities()
print(rezgetcities)
key = rezgetcities.keys()
key = ", ".join(key)
label1.configure(text=key)
cities = rezgetcities
rezgetcities = {}
for citi in cities:
    rezgetcities[citi.lower()] = cities[citi]


#"❄"
#"☀"


























































tk.mainloop()