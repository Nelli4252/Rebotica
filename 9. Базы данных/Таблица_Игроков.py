import random
import faker
import s_taper
from s_taper.consts import*

fake = faker.Faker("ru_RU")
inf_player = {
    "ID":INT+KEY,
    "NAME_SURNAME":TEXT,
    "AGE":INT,
    "LANGUAGE":TEXT,
    "PREMIUM":TEXT

}
tablichka_player = s_taper.Taper("PlayersRPGplay","Data.db").create_table(inf_player)

tablichka_player.write([1,"Саядян Нелли",12,"Русский","есть"])

data_tablichki = tablichka_player.read_all()
print(data_tablichki)
language = ("Русские","Английский","Французский","Китайский")

# for porodname in range(2,201):
#     tablichka_player.write([porodname, fake.name(), random.randint(6,90),random.choice(language),random.choice(["ecть","нет"])])
shockik = 0
for x in data_tablichki:
     if x[2] < 18:
# porodname[2] - применили индекс 2 к служебной переменной х
         shockik+=1
print(shockik)
# повысили уровень (убрали отступ) для вывода только конечного значения

age90 = tablichka_player.read("AGE",90)
age90=list(age90)
age90[2]+=1
print(age90)
tablichka_player.write(age90)










