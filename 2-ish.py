age = input('Yoshingizni kiriting: ')
if not age.isdigit():
    print("Xatolik! Musbat butun son kiritng")
else:
    age = int(age)

    if age >= 0 and age <= 6:
        print("Bogcha yoshida")
    elif age >= 7 and age <= 17:
        print("Maktab oquvchisi")
    elif age >= 18 and age <= 23:
        print("Talaba")
    elif age >= 24 and age <= 60:
        print("Ishchi")
    else:
        print("Pensiyada")