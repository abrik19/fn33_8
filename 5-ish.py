soz = input('Soz kiriting: ')
uzunlik = len(soz)

if uzunlik < 3:
    print("Juda qisqa")
elif uzunlik >= 3 and uzunlik <= 5:
    print("Qisqa soz")
elif uzunlik >= 6 and uzunlik <= 10:
    print("Ortacha soz")
else:
    print("Uzun soz")

if soz.isupper():
    print("Soz katta xarflarda yozilgan")
else:
    print("Soz katta xarflarda yozilmagan")