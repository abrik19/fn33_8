matn = input("Matn kiriting: ").lower()

if matn.startswith("salom"):
    print("Salomlashuv mavjud")

if matn.endswith("xayr"):
    print("Xayrlashuv mavjud")

if "python" in matn:
    print("Python haqida gap ketmoqda")

if not (matn.startswith("salom") or matn.endswith("xayr") or "python" in matn):
    print("Kerakli soz topilmadi")