telefon = input('Telefon raqamini kiriting: ')

if telefon.startswith('+998') and len(telefon) == 13 and telefon[1:].isdigit():
    print("Telefon raqami togri")
else:
    print("Telefon raqami notogri")