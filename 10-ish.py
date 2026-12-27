yosh = input("Yoshingizni kiriting: ")
kun = input("Haftaning kunini kiriting: ").lower()

if not yosh.isdigit():
    print("Xatolik! Yoshni togri kiriting")
else:
    yosh = int(yosh)

    if yosh <= 6:
        narx = 0
    elif yosh >= 7 and yosh <= 17:
        narx = 15000
    elif yosh >= 18 and yosh <= 25:
        narx = 25000
    elif yosh >= 26 and yosh <= 60:
        narx = 35000
    else:
        narx = 20000

    if kun == "yakshanba":
        narx = narx - narx * 20 / 100

    print("Chipta narxi:", narx, "som")