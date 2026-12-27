username = input('Username: ')
password = input('Password: ')

if username == "" or password == "":
    print("Joylar bosh bolmasligi kerak")
elif username == "minoj" and password == "minoj20":
    print("Minoj panelga xush kelibsiz")
elif username == "student" and password == "1234":
    print("Oquvchi kabinetiga xush kelibsiz")
else:
    print("Login yoki parol notogri")