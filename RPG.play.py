import random

class Puppy:
    def __init__(self,name = "Жучик",damage=10,health=250):
        self.name = name
        self.health = health
        self.win = 0
        self.damage = damage
    def attack(self,target):
        target.health -= self.damage
        print(f"{self.name} укусил врага! у его осталось {target.health} здоровья!")
        if target.health <= 0:
            print(f"{self.name} победил(а),{target.name}! )))")
            self.win += 1
            if random.random() < 0.80:
                life = random.randint(40,60)
                self.health += life
                print(f"Вау! {self.name} нашeл косточку!(+{life}) всего здоровья - {self.health}")
            return False
        return True


print("""    У щенка был не один хозяин... в последний раз он потерялся и через какоето время его нашла городская семейка,
но он был в ней несчастлив тем что он каждый день вспоминал своего первого хозяина.      
Но в один день он решил отправится в дорогу,в путь к первому и лучшему в его в жизни хозяина  
который жил в глубине леса на лесной опушке в дряхлой хижине рядом с чистой речкой.""")

input("-"*150)

class Enemy:
    Enemywen = {
            "Надоедливая чайка": (50, 80),
            "Беспощадный ДОГхантер": (100, 50),
            "Ворчливый дворник": (120,70),
            "Глупые голуби": (350, 5),
            "Мальчик с рагаткой": (50, 75),
            "Вонючий скунс": (50, 50),
            "Чистоплотный енотик": (90,55),

    }

    def __init__(self):
        self.name = random.choice(list(self.Enemywen))
        self.health = self.Enemywen[self.name][0]
        self.damage = self.Enemywen[self.name][1]
        print(f"\n{puppy.name} увидел своего старого врага {self.name} у его {self.health} - здоровья, {self.damage} - урона!")

    def attack(self,target):
        target.health -= self.damage
        print(f"{self.name} атакавал вас!! у вас осталось {target.health} здоровья!")
        if target.health <= 0:
            print(f"К сожелению вы не смогли победить {self.name}, не расстраивайтесь, побробуйте еще раз!)))")
            return False
        return True



     #list(self.Enemywen)
class EnemyFOREST:
    def __init__(self):
        self.name = "Хитрая лиса"
        self.health = 350
        self.damage = 150
        print(f"{puppy.name} увидел хитрую лисицу! {self.name} у ее {self.health} - здоровья, {self.damage} - урона!")
    EnemywenFOREST = {
            "Разгневанные ОСЫ": (1000, 50),
            "Колючий ежик": (200,70),
            "Ядовитая гадюка": (350,100),
            "Быстрый зайчик": (200, 90),
            "Ловкая рысь": (600, 150),
            "Бесячие КОМАРИКИ": (900, 10),
            "Хвастливые белки": (600,60),

         }

class BOSSES:
    BOSSiki = {
            "Гордая мама-медведица": (1000,17),
            "Беззащитные медвежата": (250, 20),

            "Неутомимую сову": (1000,27),

            "Охотничья овчарка": (300, 30),
            "Безжалостный охотник": (650, 20),

            "Слепой волк": (1500, 10),

            "Жестокий кот-сфинкс": (350, 15),

            "Суровые ворон": (120,40),
          }

    def __init__(self):
       self.name,param = self.BOSSiki.popitem()
       self.health,self.damage = param
       print(f"\n{puppy.name} внезапно вступает в битву с боссом! {self.name} у его {self.health} - здоровья, {self.damage} - урона!")

    def attack(self, target):
        target.health -= self.damage
        print(f"{self.name} атакавал вас!! у вас осталось {target.health} здоровья!")
        if target.health <= 0:
            print(f"К сожелению вы не смогли одолеть {self.name}, не расстраивайтесь, побробуйте еще раз!)))")
            return False
        return True

def vxod():
    print("Добро пожаловать!")
    name = input("Как зовут твоего щенка? ")
    poroda = {
        "Лабрадор": (250,55),
        "Бульдог":  (240,55),
        "Дворняга": (235,50),
        "Чихуахуа": (250,50),
        "Шпиц":     (215,50),
        "Корги":    (230,50),
        "Японский хин": (250,55)

    }
    por = input(f"Какой породы твой щеночек?\n{tuple(poroda)}\n--> ").capitalize()
    while por not in poroda:
        por = input(f"Выбери из списка: {tuple(poroda)}\n--> ").capitalize()

    xarakter = {
        "Веселый": (1.1,1.3),
        "Храбрый":  (0.9,1.5),
        "Умный": (1.7,0.5),
    }
    xar = input(f"Какого характера твой щеночек?\n{tuple(xarakter)}\n--> ").capitalize()
    while xar not in xarakter:
        xar = input(f"Выбери из списка: {tuple(xarakter)}\n--> ").capitalize()

    health = int(poroda[por][0]*xarakter[xar][0])
    damage = int(poroda[por][1]*xarakter[xar][1])
    print(f"У твоего щеночка {health} - здоровья, {damage} - урон!")
    print(f"Выбежав из дома {name} увидел насколько это опасный мир.")
    input("Нажмите <Enter> чтобы начать свой долгий путь!\n")
    return Puppy(name, damage, health)

def adventure():
    if puppy.win %10 == 0 and puppy.win != 0:
        enemy = BOSSES()
    else:
        enemy = Enemy()
    vebor = input("Хочеш сражаться за свою гордость и цель? <да или нет> ").capitalize()
    while vebor not in ["Да","Нет"]:
        vebor = input(f"У тебе один ответ,дружок,да или нет. \n--> ").capitalize()
    if vebor == "Да":
        print("Поединок начался!")
        poedinochek(enemy)
    else:
        luck = random.random()
        print(luck)
        if luck < 0.6:
            print("Побег удался!")
            adventure()
        else:
            print("Побег не удался!Тебе нужно сражаться!")
            poedinochek(enemy)

def poedinochek(enemy):
    winlose = puppy.attack(enemy)
    if winlose == True:
        winlose = enemy.attack(puppy)
        if winlose == True:
            poedinochek(enemy)
    else:
        if BOSSES.BOSSiki != {}:
            adventure()























































puppy = vxod()
adventure()
print("(<-_Конец игры_->)")
quit()