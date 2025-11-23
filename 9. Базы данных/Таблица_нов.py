import faker
import s_taper
from s_taper.consts import*

fake = faker.Faker("ru_RU")
cxema = {
    "ID":INT+KEY,
    "PORODA":TEXT,
    "NAME":TEXT,
    "XAPAKTEP":TEXT,
    "HP":INT,
    "DMG":INT
}
tablichka = s_taper.Taper("Players","Data.db").create_table(cxema)

tablichka.write([3,"Японский хин","Плюша","Храбрый",216,82])

data_tablichki = tablichka.read_all()
print(data_tablichki)

xarakter = {
        "Веселый": (1.1,1.3),
        "Храбрый":  (0.9,1.5),
        "Умный": (1.7,0.5),
    }

poroda = {
        "Лабрадор": (250,55),
        "Бульдог":  (240,55),
        "Дворняга": (235,50),
        "Чихуахуа": (250,50),
        "Шпиц":     (215,50),
        "Корги":    (230,50),
        "Японский хин": (250,55)

    }

id = 1
for porodname in poroda:
    for xarakname in xarakter:
        hp = poroda[porodname][0] * xarakter[xarakname][0]
        dm = poroda[porodname][1] * xarakter[xarakname][1]
        # tablichka.write([id,porodname,fake.user_name(),xarakname,hp,dm])
        # id+=1

hpmaxim = tablichka.read("HP",193.5)
hpmaxim = list(hpmaxim)
for b in tablichka.read("HP"):
    if b[4] > hpmaxim:
        hpmaxim = tablichka.read("NAME")
print(hpmaxim)

# maxim = Spisok[0]
# for x in Spisok:
#      if x > maxim:
#           maxim = x
# print(maxim)









