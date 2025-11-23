from pprint import pprint

dryzia_nomer_telefonu = {
    'Сережа': ['номер телефона', '783673990', '702738270'],
    'Аня': 'номер телефона, 864654850',
    'Маша': 'номер телефона, 760730926',
    'Илья': 'номер телефона, 729563193',
    'Юлий': 'номер телефона, 895761139',
}


pprint(dryzia_nomer_telefonu)

dryzia_nomer_telefonu["Олег"] = "Он хочет телефон"
pprint(dryzia_nomer_telefonu)

dryzia_nomer_telefonu["Маша"] = "номер телефона, 360730926"

pprint(dryzia_nomer_telefonu)

del dryzia_nomer_telefonu["Юлий"]
pprint(dryzia_nomer_telefonu)

print(dryzia_nomer_telefonu["Сережа"][2][0])
print(dryzia_nomer_telefonu["Сережа"][2])