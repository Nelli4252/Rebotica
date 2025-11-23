class snewnee_barsiki_zapovednik:
    color = "grey,white,"
    comouflage = "spots like a leopard,"
    big = "big,"
    beautiful = "beautiful,"
    wild = "wild,"
    love_cold_u_meat = "love cold and meat,"
    eating_meat = "eating meat,"
    strong = "strong,"
    nimble = "nimble,"
    tricky = "tricky,"
    fast = "fast,"
    long_tail = "long tail,"
    endangered = "endangered,"
    ocebei_v_mire = "2700,3300 ocebeu vo vsem mire."
    razmer = "160,"

barsik = snewnee_barsiki_zapovednik()
print(barsik.fast,barsik.big,barsik.wild,barsik.strong,barsik.tricky,barsik.nimble,barsik.razmer,barsik.color,barsik.long_tail,barsik.beautiful,barsik.endangered,barsik.love_cold_u_meat,barsik.eating_meat,barsik.comouflage,barsik.ocebei_v_mire)

kakou_to_spisok = []

for x in range(150):
    kakou_to_spisok.append(snewnee_barsiki_zapovednik())

print(kakou_to_spisok)