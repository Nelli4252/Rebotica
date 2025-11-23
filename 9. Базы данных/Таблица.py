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

# tablichka.write([3,"Японский хин","Плюша","Храбрый",216,82])

data_tablichki = tablichka.read_all()
# print(data_tablichki)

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

pers = tablichka.read_all()
otvet = pers[20]
for x in pers:
     if x[4] > otvet[4]:
         otvet = x
# print(otvet)

otvet = pers[0]
for x in pers:
     if x[5] < otvet[5]:
         otvet = x
# print(otvet)

for porod in poroda:
    pers1poroda = tablichka.read("PORODA",porod)
    # print(pers1poroda)
    hp_pers = 0
    dm_pers = 0
    for x in pers1poroda:
        hp_pers+=x[4]
        dm_pers+=x[5]
    hp_pers = hp_pers/len(pers1poroda)
    dm_pers = dm_pers/len(pers1poroda)
    print(porod,int(hp_pers),int(dm_pers))



