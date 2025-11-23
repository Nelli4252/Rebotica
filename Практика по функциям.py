def hetniu(spisokH):
    otvet = 0
    for x in spisokH:
        if x %2 == 0:
            otvet += 1
    return (otvet)


Z = hetniu(spisokH=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20.])
print(Z)


def Bez_Povtorov(spisok):
    otvet = []
    for x in spisok:
        if x not in otvet:
            otvet.append(x)
    return(otvet)

V = Bez_Povtorov(spisok=[1,1,2,3,3,3,4,5,5,6,7,7,7,7.])
print(V)

def stro4ka():
    slovo = input("Впишите предложение--> :")
    slovo.split(slovo)
    slovo = slovo.split()
    return(slovo)

A = stro4ka()
print(A)





