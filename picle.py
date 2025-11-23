import pickle

class Flower:
    def __init__(self, color="red", listok=3):
        self.color = color
        self.listok = listok



flower1 = Flower(color="white",listok=2)
print(flower1.__dict__)
flower2 = Flower(listok=5)
print(flower2.__dict__)

with open("flower.pickle","wb")as file:
    rezult = pickle.dumps(flower1)
    file.write(rezult)
    print(len(rezult),rezult)



