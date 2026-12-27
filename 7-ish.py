narx = input('Mahsulot narxini kiriting: ')
yosh = input('Yoshingizni kiriting: ')

if  not narx.isdigit() or not yosh.isdigit():
    print("Xatolik! Narx va yoshni raqamda kiriting")
else:
    narx = int(narx)
    yosh = int(yosh)

    if yosh < 18:
        chegirma = 10
    elif yosh >= 18 and yosh <= 60:
        chegirma = 0
    else:
        chegirma = 15

    yakuniy = narx - narx * chegirma / 100
    print("Yakuniy narx:", yakuniy)