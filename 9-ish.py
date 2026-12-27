a = input("Birinchi tomon: ")
b = input("Ikkinchi tomon: ")
c = input("Uchinchi tomon: ")

if not a.isdigit() or not b.isdigit() or not c.isdigit():
    print("Xatolik! Musbat butun son kiriting")
else:
    a = int(a)
    b = int(b)
    c = int(c)

    if a + b > c and a + c > b and b + c > a:
        print("Uchburchak hosil qilish mumkin!")
    else:
        print("Uchburchak hosil qilib bolmaydi!")