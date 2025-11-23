# def decorator(func):
#     def wrapper():
#         print("Начало декоратора")
#         func()
#         print("Конец декоратора")
#     return wrapper
#
# @decorator
# def main():
#     print("Функция работает:")
#
# main()
import time


def bread(func):
     def wrapper(tyn):
         print("<[########]>")
         func(tyn)
         print("<[########]>")
     return wrapper

@bread
def main(ingredient):
    for c in ingredient:
        print(c)
print("it's russan cheeseburger")
ingredient = ["_-салатик-_","-#котлета#-","_~-сырок-~_",]

main(ingredient)
# main(ingredient[1:3])








